package org.blindsystems.cyclope.navigation.core

import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertThrows
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.IOException
import java.net.URLDecoder

/**
 * Pedestrian crossings on the hand-made route A --100 m north--> C (turn right) --150 m east--> D.
 * Route nodes: 101 (A), 102 (50 m, plain crossing), 103 (100 m, zebra + lights), 104 (D).
 */
class CrossingsTest {
    private val route = OsrmParser.parse(fixture("osrm_route_handmade.json"))
    private val overpassAnswer = fixture("overpass_crossings_handmade.json")

    private fun onRoute(): List<Crossing> {
        val client = OverpassClient("ua", http = { _, _ -> overpassAnswer }, limiter = RateLimiter(0))
        return client.crossingsOnRoute(route)
    }

    // ------------------------------------------------------------------ OSRM node ids

    @Test
    fun osrmNodeIdsAreParsedFromTheAnnotation() {
        assertEquals(listOf(101L, 102L, 103L, 104L), route.nodeIds)
    }

    @Test
    fun osrmWithoutNodeAnnotationGivesNoNodeIds() {
        val noAnnotation = """{"code":"Ok","routes":[{"geometry":{"coordinates":[]},"legs":[{"steps":[]}]}]}"""
        assertTrue(OsrmParser.parse(noAnnotation).nodeIds.isEmpty())
        val emptyAnnotation = """{"code":"Ok","routes":[{"geometry":{"coordinates":[]},"legs":[{"steps":[],"annotation":{}}]}]}"""
        assertTrue(OsrmParser.parse(emptyAnnotation).nodeIds.isEmpty())
    }

    // ------------------------------------------------------------------ Overpass parser

    @Test
    fun overpassParserReadsZebraAndSignalTags() {
        val crossings = OverpassParser.parse(overpassAnswer).associateBy { it.osmId }
        assertEquals(setOf(103L, 102L, 999L, 555L, 777L, 666L), crossings.keys) // the way 888 is ignored

        assertEquals(Crossing(103, GeoPoint(48.7108993, 2.17), zebra = true, signals = true), crossings[103])
        assertEquals(Crossing(102, GeoPoint(48.7104497, 2.17), zebra = false, signals = false), crossings[102])
        assertTrue(crossings.getValue(999).zebra) // older crossing=zebra
        assertTrue(crossings.getValue(555).zebra) // older crossing_ref=zebra
        assertTrue(crossings.getValue(555).signals) // older crossing=traffic_signals
        assertTrue(crossings.getValue(777).zebra) // crossing:markings=zebra:bicolour
        assertFalse(crossings.getValue(777).signals) // crossing:signals=no
        assertFalse(crossings.getValue(666).zebra) // no tags at all
    }

    @Test
    fun overpassParserSkipsElementsWithoutIdOrPosition() {
        val body = """{"elements":[
            {"id":0,"lat":1.0,"lon":2.0},
            {"type":"way","id":1,"lat":1.0,"lon":2.0},
            {"type":"node","lat":1.0,"lon":2.0},
            {"type":"node","id":2,"lon":2.0},
            {"type":"node","id":3,"lat":1.0}
        ]}"""
        assertTrue(OverpassParser.parse(body).isEmpty())
    }

    @Test
    fun overpassErrorWithoutElementsThrows() {
        assertThrows(IOException::class.java) { OverpassParser.parse("""{"remark":"runtime error: timeout"}""") }
    }

    @Test
    fun zebraAndSignalRulesIgnoreOtherValues() {
        assertFalse(OverpassParser.isZebra(mapOf("crossing:markings" to "lines", "crossing" to "marked")))
        assertFalse(OverpassParser.hasSignals(mapOf("crossing:signals" to "no", "crossing" to "uncontrolled")))
    }

    // ------------------------------------------------------------------ Overpass client

    @Test
    fun clientQueriesTheRouteBoundingBoxAndKeepsOnlyRouteCrossingsInWalkingOrder() {
        var seenUrl = ""
        var seenHeaders = emptyMap<String, String>()
        val http = HttpGet { url, headers -> seenUrl = url; seenHeaders = headers; overpassAnswer }
        val client = OverpassClient("CyclopeGEN3-test/0.1", http = http, limiter = RateLimiter(0))

        val crossings = client.crossingsOnRoute(route)

        // 999, 555, 777 and 666 are near the route but not on it: the user does not cross there.
        assertEquals(listOf(102L, 103L), crossings.map { it.osmId })
        assertTrue(seenUrl.startsWith("https://overpass-api.de/api/interpreter?data="))
        val query = URLDecoder.decode(seenUrl.substringAfter("?data="), "UTF-8")
        assertEquals(
            "[out:json][timeout:25];node[\"highway\"=\"crossing\"](48.709700,2.169700,48.711199,2.172344);out body;",
            query,
        )
        assertEquals("CyclopeGEN3-test/0.1", seenHeaders["User-Agent"])
    }

    @Test
    fun routeWithoutNodeIdsMakesNoRequest() {
        val client = OverpassClient("ua", http = { _, _ -> throw AssertionError("no request expected") }, limiter = RateLimiter(0))
        assertTrue(client.crossingsOnRoute(route.copy(nodeIds = emptyList())).isEmpty())
        assertTrue(client.crossingsOnRoute(route.copy(geometry = emptyList())).isEmpty())
    }

    // ------------------------------------------------------------------ guidance

    @Test
    fun eachCrossingIsAnnouncedOnceAt20Metres() {
        val f = RouteFollower(route, crossings = onRoute())
        assertEquals(50.0, f.crossingAlongM[0], 0.5)
        assertEquals(100.0, f.crossingAlongM[1], 0.5)
        f.start()

        val events = walk(route.geometry, 1.0).flatMap { f.update(it, 5.0) }

        val kinds = events.map { it::class.simpleName }
        assertEquals(listOf("CrossingAhead", "Prepare", "CrossingAhead", "Now", "Prepare", "Arrived"), kinds)
        val first = events[0] as GuidanceEvent.CrossingAhead
        assertEquals(102L, first.crossing.osmId)
        assertTrue(first.distanceM in 19.0..20.0)
        assertEquals("Traversée de rue dans 20 mètres.", first.message)
        assertEquals("Passage piéton dans 20 mètres, avec feu.", events[2].message)
        assertEquals(Priority.INSTRUCTION, events[2].priority)
    }

    @Test
    fun crossingAlreadyPassedAfterAGpsJumpIsNotAnnounced() {
        val f = RouteFollower(route, crossings = onRoute())
        val start = route.geometry.first()
        assertTrue(f.update(Geo.destination(start, 0.0, 10.0), 5.0).isEmpty())

        // Jump from 10 m to 60 m: the crossing at 50 m is behind us, too late to warn.
        val afterJump = f.update(Geo.destination(start, 0.0, 60.0), 5.0)
        assertTrue(afterJump.none { it is GuidanceEvent.CrossingAhead })

        val later = f.update(Geo.destination(start, 0.0, 85.0), 5.0)
        assertEquals(103L, (later.single { it is GuidanceEvent.CrossingAhead } as GuidanceEvent.CrossingAhead).crossing.osmId)
    }

    @Test
    fun noCrossingAnnouncementOnceArrived() {
        val atDestination = Crossing(104, route.geometry.last(), zebra = true, signals = false)
        val f = RouteFollower(route, crossings = listOf(atDestination))
        val turn = route.geometry[2]
        assertTrue(f.update(Geo.destination(turn, 90.0, 100.0), 5.0).none { it is GuidanceEvent.CrossingAhead })
        // One fix straight into the arrival zone: "you have arrived" only, no crossing warning.
        val events = f.update(Geo.destination(turn, 90.0, 145.0), 5.0)
        assertEquals(listOf("Arrived"), events.map { it::class.simpleName })
    }

    @Test
    fun crossingAndItsEventAreValueObjects() {
        val c = Crossing(7, GeoPoint(48.71, 2.17), zebra = true, signals = false)
        val (id, point, zebra, signals) = c
        assertEquals(c, Crossing(id, point, zebra, signals))
        assertEquals(1, setOf(c, c.copy()).size)
        assertTrue(c.toString().contains("osmId=7"))

        val e = GuidanceEvent.CrossingAhead(c, 20.0, "Passage piéton dans 20 mètres.")
        val (crossing, distanceM, message, priority) = e
        assertEquals(e, GuidanceEvent.CrossingAhead(crossing, distanceM, message, priority))
        assertEquals(1, setOf(e, e.copy()).size)
        assertTrue(e.toString().contains("distanceM=20.0"))
    }

    @Test
    fun crossingSentencesInFrenchAndEnglish() {
        val fr = InstructionFormatter(Lang.FR)
        val en = InstructionFormatter(Lang.EN)
        val p = GeoPoint(48.71, 2.17)
        assertEquals("Passage piéton dans 10 mètres, avec feu.", fr.crossing(Crossing(1, p, zebra = true, signals = true), 10.0))
        assertEquals("Traversée de rue dans 20 mètres.", fr.crossing(Crossing(2, p, zebra = false, signals = false), 20.0))
        assertEquals("Zebra crossing in 15 meters.", en.crossing(Crossing(3, p, zebra = true, signals = false), 15.0))
        assertEquals("Street crossing in 5 meters, with traffic lights.", en.crossing(Crossing(4, p, zebra = false, signals = true), 3.0))
    }
}
