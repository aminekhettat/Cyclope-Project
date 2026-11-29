package com.example.essai

import android.content.Context
import android.speech.tts.TextToSpeech
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import java.util.Locale

/**
 * États possibles d'un feu piéton, tels que la vision les fournira plus tard.
 *
 * Ici ils sont déclenchés à la main par des boutons : c'est une **simulation** de la détection.
 *
 * @property label texte court affiché sur le bouton.
 * @property message phrase prononcée par le téléphone. Volontairement factuelle ("détecté") :
 * le système annonce ce qu'il croit voir, il ne donne pas d'ordre de traverser.
 */
enum class PedestrianLight(val label: String, val message: String) {
    RED("Rouge", "Feu rouge détecté"),
    GREEN("Vert", "Feu vert détecté"),
    UNKNOWN("Inconnu", "Feu non identifié, restez prudent"),
}

/**
 * Enveloppe autour du moteur de synthèse vocale Android ([TextToSpeech]).
 *
 * C'est une première version du futur bloc « Voix » de l'architecture : les autres blocs
 * (vision, navigation, état du lien) appelleront [speak] sans connaître les détails d'Android.
 *
 * Point important : le moteur s'initialise **de façon asynchrone**. Après la création, il faut
 * attendre qu'Android appelle la fonction de rappel (callback) avant de pouvoir parler ; d'où [ready].
 *
 * @param context contexte Android, nécessaire pour se connecter au moteur de synthèse vocale.
 */
class Speaker(context: Context) {

    private var engine: TextToSpeech? = null

    /** `true` quand le moteur est initialisé et que la langue française est disponible. */
    var ready by mutableStateOf(false)
        private set

    /** Message d'état lisible, utile pour comprendre pourquoi la voix ne marche pas. */
    var statusText by mutableStateOf("Initialisation de la voix…")
        private set

    init {
        engine = TextToSpeech(context.applicationContext) { status -> onEngineInit(status) }
    }

    /**
     * Callback appelé par Android quand le moteur a fini de s'initialiser.
     *
     * @param status [TextToSpeech.SUCCESS] ou [TextToSpeech.ERROR].
     */
    private fun onEngineInit(status: Int) {
        if (status != TextToSpeech.SUCCESS) {
            statusText = "Moteur de synthèse vocale indisponible"
            return
        }
        val result = engine?.setLanguage(Locale.FRANCE) ?: return
        if (result >= TextToSpeech.LANG_AVAILABLE) {
            ready = true
            statusText = "Voix prête"
        } else {
            statusText = "Voix française non installée (Paramètres > Synthèse vocale)"
        }
    }

    /**
     * Prononce [text] en **remplaçant** ce qui est en cours.
     *
     * Choix de conception : [TextToSpeech.QUEUE_FLUSH] vide la file avant de parler, donc un message
     * périmé (un ancien feu) n'est jamais lu après un message plus récent.
     * L'alternative [TextToSpeech.QUEUE_ADD] mettrait les messages bout à bout : plus simple,
     * mais le retard s'accumule.
     *
     * @param text phrase à prononcer. Ignorée si la voix n'est pas encore [ready].
     */
    fun speak(text: String) {
        if (!ready) return
        engine?.speak(text, TextToSpeech.QUEUE_FLUSH, null, "cyclope-message")
    }

    /** Arrête la parole et libère le moteur. À appeler quand l'écran disparaît (sinon fuite de ressources). */
    fun shutdown() {
        engine?.stop()
        engine?.shutdown()
        engine = null
        ready = false
    }
}

/**
 * Écran unique : trois boutons simulent la détection d'un feu, un champ permet de faire dire
 * n'importe quelle phrase, et un texte rappelle le dernier message prononcé.
 *
 * @param modifier réglages de mise en page transmis par l'appelant.
 */
@Composable
fun VoiceScreen(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    val speaker = remember { Speaker(context) }
    DisposableEffect(speaker) { onDispose { speaker.shutdown() } }

    var lastMessage by remember { mutableStateOf("(rien pour l'instant)") }
    var customText by remember { mutableStateOf("Connexion perdue") }

    fun say(text: String) {
        lastMessage = text
        speaker.speak(text)
    }

    Column(
        modifier = modifier.fillMaxSize().safeDrawingPadding().padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Text("Retour vocal Cyclope (essai)", style = MaterialTheme.typography.headlineSmall)
        Text(speaker.statusText)

        Text("Simuler une détection :")
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            PedestrianLight.entries.forEach { light ->
                Button(
                    onClick = { say(light.message) },
                    enabled = speaker.ready,
                    modifier = Modifier.weight(1f),
                ) { Text(light.label) }
            }
        }

        OutlinedTextField(
            value = customText,
            onValueChange = { customText = it },
            label = { Text("Phrase à dire") },
            modifier = Modifier.fillMaxWidth(),
        )
        Button(onClick = { say(customText) }, enabled = speaker.ready) { Text("Parler") }

        Text("Dernier message : $lastMessage")
    }
}