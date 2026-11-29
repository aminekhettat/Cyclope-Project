package com.example.essai

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

/**
 * Les écrans de l'application. Ajouter un essai = ajouter une valeur ici, un bouton dans [MenuScreen]
 * et une ligne dans le `when` de [AppRoot].
 */
enum class AppScreen { MENU, COUNTER, VOICE }

/**
 * Écran d'accueil : un bouton par essai.
 *
 * @param onOpen fonction appelée avec l'écran choisi. L'écran du menu ne sait pas *comment* on change d'écran,
 * il prévient seulement l'appelant (principe courant : l'état est géré plus haut, ici dans [AppRoot]).
 * @param modifier réglages de mise en page transmis par l'appelant.
 */
@Composable
fun MenuScreen(onOpen: (AppScreen) -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize().safeDrawingPadding().padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Text("Essais Kotlin", style = MaterialTheme.typography.headlineSmall)
        Button(onClick = { onOpen(AppScreen.COUNTER) }) { Text("Premier essai : prénom et compteur") }
        Button(onClick = { onOpen(AppScreen.VOICE) }) { Text("Retour vocal") }
    }
}

/**
 * Racine de l'application : choisit l'écran à afficher.
 *
 * L'écran courant est mémorisé avec `rememberSaveable`, donc il survit à une rotation du téléphone.
 * Le bouton « retour » du système ramène au menu quand on est dans un essai.
 * Quand un écran est quitté, ses ressources sont libérées (par exemple la voix dans [VoiceScreen]).
 */
@Composable
fun AppRoot() {
    var screen by rememberSaveable { mutableStateOf(AppScreen.MENU) }

    // enabled = false quand on est déjà au menu : le retour ferme alors l'application comme d'habitude.
    BackHandler(enabled = screen != AppScreen.MENU) { screen = AppScreen.MENU }

    when (screen) {
        AppScreen.MENU -> MenuScreen(onOpen = { screen = it })
        AppScreen.COUNTER -> FirstScreen()
        AppScreen.VOICE -> VoiceScreen()
    }
}

/**
 * Point d'entrée de l'application : affiche [AppRoot].
 */
class MainActivity : ComponentActivity() {

    /**
     * Appelée à la création de l'Activity.
     *
     * @param savedInstanceState état sauvegardé d'une instance précédente, ou `null` au premier lancement.
     */
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme { AppRoot() }
        }
    }
}