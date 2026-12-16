package org.blindsystems.cyclope.navigation.core

import kotlinx.serialization.json.Json
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.doubleOrNull
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import kotlinx.serialization.json.longOrNull
import java.io.IOException
import java.net.URLEncoder
import java.util.Locale

/**
 * A pedestrian crossing from OpenStreetMap (a node tagged highway=crossing).
 * OSRM does not report crossings, so we get them from the OSM data (Overpass API).
 */
data class Crossing(
    val osmId: Long,
    val point: GeoPoint,
    /** Zebra markings (white stripes) on the road. */
    val zebra: Boolean,
    /** Traffic lights for pedestrians. */
    val signals: Boolean,
)

object OverpassParser {
    private val json = Json { ignoreUnknownKeys = true }

    /** Parses an Overpass "[out:json]" answer. Elements that are not nodes with a position are ignored. */
    fun parse(body: String): List<Crossing> {
        val root = json.parseToJsonElement(body).jsonObject
        val elements = root["elements"]?.jsonArray ?: throw IOException("Overpass: no elements in the answer")
        return elements.mapNotNull { element ->
            val o = element.jsonObject
            val id = o["id"]?.jsonPrimitive?.longOrNull
            val lat = o["lat"]?.jsonPrimitive?.doubleOrNull
            val lon = o["lon"]?.jsonPrimitive?.doubleOrNull
            if (o["type"]?.jsonPrimitive?.contentOrNull != "node" || id == null || lat == null || lon == null) {
                null
            } else {
                val tags = o["tags"]?.jsonObject?.mapValues { it.value.jsonPrimitive.content }.orEmpty()
                Crossing(id, GeoPoint(lat, lon), isZebra(tags), hasSignals(tags))
            }
        }
    }

    /** crossing:markings=zebra (also zebra:bicolour, zebra:double...), or the older crossing=zebra / crossing_ref=zebra. */
    fun isZebra(tags: Map<String, String>): Boolean =
        tags["crossing:markings"]?.startsWith("zebra") == true ||
                tags["crossing"] == "zebra" ||
                tags["crossing_ref"] == "zebra"

    /** crossing:signals=yes, or the older crossing=traffic_signals. */
    fun hasSignals(tags: Map<String, String>): Boolean =
        tags["crossing:signals"] == "yes" || tags["crossing"] == "traffic_signals"
}

/**
 * Overpass API = read-only search in the OpenStreetMap data.
 * Public server usage policy: identifying User-Agent, moderate use (one query per route is fine).
 */
class OverpassClient(
    private val userAgent: String,
    private val baseUrl: String = "https://overpass-api.de/api/interpreter",
    private val http: HttpGet = UrlConnectionHttpGet(readTimeoutMs = 30_000),
    private val limiter: RateLimiter = RateLimiter(1100),
) {
    /**
     * The crossings the user will really walk over, in walking order.
     * Returns an empty list (without any request) if the route has no node ids.
     */
    fun crossingsOnRoute(route: Route): List<Crossing> {
        if (route.nodeIds.isEmpty() || route.geometry.isEmpty()) return emptyList()
        // Position of each node in the route, to sort the crossings in walking order.
        val order = HashMap<Long, Int>()
        route.nodeIds.forEachIndexed { i, id -> order.putIfAbsent(id, i) }

        val lats = route.geometry.map { it.lat }
        val lons = route.geometry.map { it.lon }
        val found = crossingsIn(
            south = lats.min() - MARGIN_DEG,
            west = lons.min() - MARGIN_DEG,
            north = lats.max() + MARGIN_DEG,
            east = lons.max() + MARGIN_DEG,
        )
        return found.filter { it.osmId in order }.sortedBy { order.getValue(it.osmId) }
    }

    /** Every highway=crossing node inside the bounding box (degrees). */
    fun crossingsIn(south: Double, west: Double, north: Double, east: Double): List<Crossing> {
        val query = String.format(
            Locale.US,
            "[out:json][timeout:25];node[\"highway\"=\"crossing\"](%.6f,%.6f,%.6f,%.6f);out body;",
            south, west, north, east,
        )
        val url = "$baseUrl?data=" + URLEncoder.encode(query, "UTF-8")
        limiter.acquire()
        return OverpassParser.parse(http.get(url, mapOf("User-Agent" to userAgent)))
    }

    private companion object {
        /** About 30 m around the route, so that nodes exactly on the edge are not missed. */
        const val MARGIN_DEG = 0.0003
    }
}