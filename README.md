
# 🏆 Livrable final — Version finale du projet

## 🎮 Présentation de la version finale

La version finale de Reflex Challenge est un jeu interactif permettant de mesurer le temps de réaction du joueur.

Tous les composants sont intégrés dans un programme principal développé en MicroPython sur l'Arduino Nano ESP32.

Le jeu propose trois niveaux de difficulté, des effets visuels et sonores, ainsi qu'un système de sauvegarde permanente des meilleurs temps de réaction.

## ✅ Fonctionnalités finales

- Sélection de trois niveaux de difficulté.
- Délai de départ aléatoire entre 2 et 5 secondes.
- Mesure du temps de réaction en millisecondes.
- Détection des faux départs.
- Détection des réactions trop lentes.
- Affichage des résultats sur l'écran OLED.
- Sauvegarde permanente des records dans un fichier JSON.
- Chargement automatique des records au démarrage.
- Animation de victoire lors d'un nouveau record.
- Effets sonores avec le buzzer.
- Clignotement de la DEL intégrée.
- Gestion des erreurs matérielles.
- Gestion anti-rebond du bouton.

## 🎚️ Niveaux de difficulté

Le joueur sélectionne sa difficulté en tournant le potentiomètre.

| Difficulté | Temps maximal |
|---|---:|
| 🟢 Facile | 1000 ms |
| 🟡 Moyen | 750 ms |
| 🔴 Difficile | 500 ms |

Chaque difficulté possède son propre record.

## 💾 Sauvegarde des records

Les meilleurs temps de réaction sont conservés dans un fichier nommé `records.json`, enregistré dans la mémoire interne de l'Arduino Nano ESP32.

Lorsqu'un joueur réalise un nouveau record, le programme :

1. Met à jour le record de la difficulté sélectionnée.
2. Enregistre les données dans un fichier temporaire `records.tmp`.
3. Renomme le fichier temporaire en `records.json`.
4. Déclenche l'animation de victoire.

Au démarrage, le programme charge automatiquement les records précédemment enregistrés.

Cette fonctionnalité permet de conserver les meilleurs temps même lorsque l'Arduino est éteint ou redémarré, à condition que la sauvegarde ait réussi.

Si aucun fichier de sauvegarde n'est disponible, les records sont initialisés sans valeur.

Le fichier `records.json` est généré automatiquement par le programme. Il n'est donc pas nécessaire de le déposer sur GitHub.

## 🎉 Animation de victoire

Lorsqu'un joueur réalise un nouveau record, une animation spéciale de quatre secondes est déclenchée.

| Élément | Description |
|---|---|
| 🏆 Trophée | Affiché pendant les deux premières secondes |
| 🎊 Confettis | Animation rafraîchie toutes les 100 ms |
| 📝 Message | Texte « NOUVEAU RECORD » clignotant |
| 🎵 Mélodie | Mélodie de victoire composée de six notes |
| 💡 DEL | Clignotement toutes les 100 ms |
| ⏱️ Résultat | Affichage du nouveau temps de réaction |

À la fin de l'animation, le joueur peut consulter son résultat et retourner au menu principal en appuyant sur le bouton.

## 🔄 Machine à états finale

Le programme utilise six états.

| État | Fonction |
|---|---|
| ATTENTE | Menu et sélection de la difficulté |
| PREPARATION | Attente aléatoire avant le signal |
| REACTION | Mesure du temps de réaction |
| ANIMATION_RECORD | Animation de victoire |
| RESULTAT | Affichage du résultat |
| ECHEC | Faux départ ou réaction trop lente |

## ⏱️ Gestion du temps

Les fonctions `ticks_ms()` et `ticks_diff()` permettent de gérer les différentes étapes du jeu sans utiliser de longues attentes bloquantes.

| Paramètre | Valeur |
|---|---:|
| Délai aléatoire | 2000 à 5000 ms |
| Anti-rebond du bouton | 20 ms |
| Lecture du potentiomètre dans le menu | Toutes les 100 ms |
| Durée du trophée | 2000 ms |
| Durée de l'animation | 4000 ms |
| Intervalle des notes de musique | 300 ms |
| Pause de la boucle principale | 1 ms |

La boucle principale appelle les fonctions de gestion du son et du jeu afin de maintenir un programme organisé et réactif.

## 🔊 Rétroactions du système

| Situation | Rétroaction |
|---|---|
| Préparation | DEL allumée et message d'attente |
| Signal de départ | Écran OLED inversé avec le message GO |
| Réaction réussie sans nouveau record | Son de 3000 Hz pendant 200 ms |
| Échec | Son de 1000 Hz pendant 500 ms |
| Nouveau record | Trophée, confettis, mélodie et DEL clignotante |

## 🔌 Branchement final

| Composant | Broche Arduino | GPIO |
|---|---|---:|
| Potentiomètre | A0 | 1 |
| OLED SDA | A1 | 2 |
| OLED SCL | A2 | 3 |
| Bouton-poussoir | D2 | 5 |
| Buzzer passif | D4 | 7 |
| DEL intégrée | D13 | 48 |

L'écran OLED utilise le protocole I2C avec une fréquence de communication de 100 kHz.

Tous les composants utilisent une masse commune et les modules externes sont alimentés en 3,3 V.

## 🛡️ Gestion des erreurs

| Situation | Comportement du programme |
|---|---|
| Appui avant le signal GO | Affichage d'un faux départ |
| Réaction trop lente | Affichage d'un échec |
| Rebond du bouton | Filtrage de 20 ms |
| Écran OLED non détecté | Message d'erreur et arrêt du démarrage |
| Fichier de records absent | Initialisation sans record |
| Fichier JSON invalide | Gestion de l'erreur de lecture |
| Erreur de sauvegarde | Message dans le terminal |
| Erreur matérielle pendant le jeu | Arrêt du jeu, de la DEL et du buzzer |

## 📂 Fichiers du projet

| Fichier | Description |
|---|---|
| `main.py` | Programme principal du jeu |
| `boot.py` | Configuration du démarrage |
| `ssd1306.py` | Pilote de l'écran OLED |
| `records.json` | Fichier de sauvegarde généré automatiquement |
| `records.tmp` | Fichier temporaire utilisé pendant la sauvegarde |
| `README.md` | Documentation complète du projet |

## 📊 Validation finale

| Test | Résultat |
|---|---|
| Lecture du potentiomètre | ✅ Réussi |
| Sélection des trois difficultés | ✅ Réussi |
| Fonctionnement du bouton | ✅ Réussi |
| Communication I2C | ✅ Réussi |
| Affichage OLED | ✅ Réussi |
| Mesure du temps de réaction | ✅ Réussi |
| Détection des faux départs | ✅ Réussi |
| Détection des réactions trop lentes | ✅ Réussi |
| Fonctionnement du buzzer | ✅ Réussi |
| Fonctionnement de la DEL | ✅ Réussi |
| Animation du trophée | ✅ Réussi |
| Intégration des composants | ✅ Réussi |
| Sauvegarde JSON | Implémentée |
| Conservation des records après redémarrage | À valider |
| Finition du boîtier | À finaliser |

---
