package com.example.essai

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
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

/**
 * Construit le message d'accueil affiché à l'écran.
 *
 * Cette fonction est volontairement "pure" : elle ne touche ni à l'écran ni à Android,
 * elle transforme seulement une entrée en sortie. C'est ce qui la rendra facile à tester
 * plus tard (test unitaire) sans lancer le téléphone.
 *
 * @param name prénom validé par l'utilisateur, ou `null` si rien n'a encore été validé.
 * @return la phrase à afficher : une consigne si [name] est `null` ou vide, sinon un bonjour personnalisé.
 */
fun buildGreeting(name: String?): String =
    if (name.isNullOrBlank()) "Entre ton prénom, puis appuie sur le bouton." else "Bonjour $name !"

/**
 * Écran unique de l'application : un champ de saisie, un bouton « Dire bonjour » et un compteur.
 *
 * L'écran est **décrit** à partir de variables d'état ; il n'est jamais modifié à la main.
 * Quand un état change, Jetpack Compose ré-exécute cette fonction et redessine ce qui a changé.
 *
 * Ces états sont créés avec `remember` : ils sont **perdus lors d'une rotation de l'écran**
 * (l'Activity est détruite puis recréée). `rememberSaveable` permettrait de les conserver.
 *
 * @param modifier réglages de mise en page transmis par l'appelant (taille, marges…).
 * Par défaut, [Modifier] vide.
 */
@Composable
fun FirstScreen(modifier: Modifier = Modifier) {
    var typedName by remember { mutableStateOf("") }
    var greetedName by remember { mutableStateOf<String?>(null) }
    var count by remember { mutableIntStateOf(0) }

    Column(
        modifier = modifier.fillMaxSize().safeDrawingPadding().padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Text("Mon premier essai Kotlin", style = MaterialTheme.typography.headlineSmall)

        OutlinedTextField(
            value = typedName,
            onValueChange = { typedName = it },
            label = { Text("Prénom") },
            modifier = Modifier.fillMaxWidth(),
        )

        Button(onClick = { greetedName = typedName }) { Text("Dire bonjour") }
        Text(buildGreeting(greetedName))

        Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
            Button(onClick = { count++ }) { Text("+1") }
            Button(onClick = { count = 0 }) { Text("Remis" +
                    "e à zéro") }
        }
        Text("Compteur : $count")
    }
}