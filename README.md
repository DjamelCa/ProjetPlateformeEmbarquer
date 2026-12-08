# Livrable 1 – Choix de projet et plan de projet

**Cours :** 420-314 – Système embarqué interactif  
**Session :** Automne 2026  
**Étudiant :** Djamel Eddine Benaros – 2496189  
**Équipe :** Travail individuel  
**Nom du projet :** Reflex Challenge

## 1. Description du projet

Mon projet consiste à créer un jeu de réflexes permettant de mesurer le temps de réaction d’un utilisateur à l’aide d’un Arduino Nano ESP32.

Le joueur appuie sur un bouton pour commencer une partie. Après un délai aléatoire, une DEL verte s’allume. Le joueur doit alors appuyer le plus rapidement possible sur le bouton.

Le système calcule son temps de réaction en millisecondes et affiche le résultat ainsi que son meilleur score sur un écran OLED.

Si le joueur appuie avant que la DEL s’allume, le système détecte un faux départ. Un potentiomètre permet de sélectionner la difficulté du jeu et un buzzer produit un signal sonore selon le résultat.

L’objectif est de créer un jeu interactif, autonome et simple à utiliser, sans avoir besoin d’un ordinateur.

## 2. Diagramme fonctionnel

```mermaid
flowchart TD
    A[Potentiomètre - Entrée analogique] --> C[Arduino Nano ESP32]
    B[Bouton - Entrée numérique] --> C
    C --> D[DEL verte - Sortie numérique]
    C --> E[Buzzer - Sortie PWM]
    C --> F[Écran OLED - I2C]
```

L’ESP32 interprète les données des entrées, calcule le temps de réaction, détecte les faux départs et commande les différentes sorties selon l’état du jeu.

## 3. Liste préliminaire des composants

| Composant | Quantité | Fonction |
|---|---:|---|
| Arduino Nano ESP32 | 1 | Microcontrôleur |
| Potentiomètre 10 kΩ | 1 | Sélection de la difficulté |
| Bouton-poussoir | 1 | Interaction avec le joueur |
| DEL verte | 1 | Signal de départ |
| Résistance 330 Ω | 1 | Protection de la DEL |
| Buzzer passif | 1 | Signal sonore par PWM |
| Écran OLED SSD1306 128 × 64 I2C | 1 | Affichage des résultats |
| Breadboard | 1 | Montage électronique |
| Fils de connexion | Plusieurs | Raccordement des composants |
| Boîtier en carton | 1 | Maquette finale |

## 4. Attribution préliminaire des broches

| Composant | Broche | GPIO | Type |
|---|---|---:|---|
| Potentiomètre | A0 | 1 | Entrée analogique ADC |
| Bouton-poussoir | D2 | 5 | Entrée numérique |
| DEL verte | D3 | 6 | Sortie numérique |
| Buzzer | D4 | 7 | Sortie PWM |
| OLED SDA | A4 | 11 | Communication I2C |
| OLED SCL | A5 | 12 | Communication I2C |

Les composants seront alimentés en 3,3 V selon leurs caractéristiques. Le bouton-poussoir utilisera une résistance de rappel interne PULL_UP.

## 5. Nouveau composant

Le nouveau composant prévu est un écran OLED SSD1306 de 128 × 64 pixels.

Il communique avec l’ESP32 grâce au protocole I2C. Une bibliothèque MicroPython sera utilisée pour afficher les instructions, le temps de réaction, le niveau de difficulté et le meilleur score.

## 6. Modes de fonctionnement

Le jeu comportera deux niveaux de difficulté :

- **Mode facile :** le joueur dispose de 1 000 ms pour réagir.
- **Mode difficile :** le joueur dispose de 500 ms pour réagir.

Le niveau de difficulté sera sélectionné à l’aide du potentiomètre.

Le système comportera cinq états :

- **Attente :** le système attend le démarrage d’une partie.
- **Préparation :** le système attend un délai aléatoire.
- **Réaction :** la DEL s’allume et le chronomètre démarre.
- **Résultat :** le temps de réaction est affiché.
- **Échec :** le système signale un faux départ ou un dépassement du temps autorisé.

Les temporisations seront réalisées avec les fonctions `ticks_ms()` et `ticks_diff()` afin d’éviter les attentes bloquantes.

Les valeurs du potentiomètre seront converties en pourcentage et calibrées. En cas d’erreur de communication avec l’écran OLED, le système tentera de rétablir la communication et signalera le problème à l’aide de la DEL.

## 7. Maquette finale

Le montage sera intégré dans un petit boîtier en carton représentant une mini-console de jeu. L’écran OLED, le bouton, le potentiomètre et la DEL seront accessibles à l’utilisateur. Les fils et le microcontrôleur seront organisés à l’intérieur du boîtier.

## 8. Répartition initiale du travail

Puisque je réalise le projet individuellement, je serai responsable de l’ensemble des tâches matérielles et logicielles.

| Période | Tâches prévues |
|---|---|
| 23 au 27 novembre | Choix du projet, planification et identification des composants |
| 30 novembre au 4 décembre | Branchement et test individuel des entrées et des sorties |
| 7 au 10 décembre | Programmation du jeu et intégration des composants |
| 10 décembre | Tests finaux, réalisation de la maquette et remise du projet |

## 9. Dépôt GitHub

Le présent dépôt GitHub contiendra les différents livrables, le code source, les schémas de branchement et la documentation du projet.

Des commits seront effectués régulièrement afin de conserver un historique de la progression du projet.

# Livrable 2 – Tests individuels des composants

## Objectif

L'objectif de ce livrable est de vérifier le fonctionnement de chaque composant individuellement avant de réaliser l'intégration complète du jeu.

## Résultats des tests

| Composant | Test réalisé | Résultat |
|---|---|---|
| Arduino Nano ESP32 | Exécution d'un programme MicroPython | Réussi |
| Potentiomètre | Lecture des valeurs analogiques | Réussi |
| Bouton-poussoir | Détection des appuis et des relâchements | Réussi |
| Écran OLED | Détection I2C et affichage de texte | Réussi |
| Buzzer passif | Production de sons à différentes fréquences | Réussi |
| DEL intégrée | Allumage et extinction | Réussi |

Tous les composants ont été testés individuellement avant leur intégration dans le programme principal.

# Livrable 3 – Intégration du projet

## 1. Description du projet final

Reflex Challenge est un jeu interactif permettant de mesurer le temps de réaction d'un joueur à l'aide d'un Arduino Nano ESP32 programmé en MicroPython.

Le joueur sélectionne la difficulté avec le potentiomètre, puis appuie sur le bouton pour commencer une partie. Après un délai aléatoire de 2 à 5 secondes, l'écran OLED affiche « GO !!! ».

Le joueur doit alors appuyer le plus rapidement possible sur le bouton. Le système calcule son temps de réaction en millisecondes et affiche son résultat ainsi que son meilleur score.

Le buzzer produit un son différent selon la réussite ou l'échec du joueur.

## 2. Modification du projet initial

Dans le plan initial, une DEL verte externe devait servir de signal de départ.

J'ai finalement décidé d'utiliser l'écran OLED comme signal de départ. L'écran devient lumineux et affiche le message « GO !!! », ce qui permet au joueur de reconnaître facilement le moment où il doit appuyer.

La DEL intégrée à l'Arduino est utilisée comme témoin de fonctionnement pendant la partie.

Cette modification permet de simplifier le montage tout en conservant une sortie numérique.

## 3. Composants utilisés

- Arduino Nano ESP32
- Potentiomètre
- Bouton-poussoir
- Écran OLED SSD1306 de 128 × 64 pixels
- Buzzer passif
- DEL intégrée à l'Arduino
- Breadboard
- Fils de connexion
- Câble USB

## 4. Branchement définitif

| Composant | Broche Arduino | GPIO | Type |
|---|---|---|---|
| Potentiomètre | A0 | 1 | Entrée analogique |
| Bouton-poussoir | D2 | 5 | Entrée numérique |
| Buzzer | D4 | 7 | Sortie PWM |
| OLED SDA | A4 | 11 | Communication I2C |
| OLED SCL | A5 | 12 | Communication I2C |
| DEL intégrée | D13 | 48 | Sortie numérique |

Les composants externes sont alimentés en 3,3 V et utilisent une masse commune.

Le bouton-poussoir utilise une résistance de rappel interne PULL_UP.

L'écran OLED utilise l'adresse I2C 0x3C.

## 5. Niveaux de difficulté

| Mode | Temps maximal de réaction |
|---|---|
| Facile | 1 000 ms |
| Difficile | 500 ms |

Le potentiomètre permet de sélectionner le niveau de difficulté avant de commencer une partie.

Le meilleur score est enregistré séparément pour chaque difficulté pendant la session de jeu.

## 6. États du système

Le programme utilise cinq états de fonctionnement.

| État | Description |
|---|---|
| ATTENTE | Affichage du menu et sélection de la difficulté |
| PREPARATION | Attente d'un délai aléatoire de 2 à 5 secondes |
| REACTION | Affichage du signal GO et mesure du temps de réaction |
| RESULTAT | Affichage du résultat et du meilleur score |
| ECHEC | Détection d'un faux départ ou d'un dépassement du temps autorisé |

## 7. Rétroactions

Le système utilise plusieurs formes de rétroaction :

- Visuelle : affichage des instructions, du signal de départ, des résultats et des erreurs sur l'écran OLED.
- Sonore : production de sons différents avec le buzzer selon le résultat.
- Lumineuse : utilisation de la DEL intégrée comme témoin de fonctionnement.

## 8. Organisation du programme

Le programme est divisé en plusieurs fonctions afin de faciliter sa lecture et sa maintenance.

Les principales fonctions permettent de gérer :

- L'affichage sur l'écran OLED.
- La lecture du potentiomètre.
- La sélection de la difficulté.
- La lecture du bouton et son anti-rebond.
- La production des sons.
- Les différents états du jeu.
- Le calcul du temps de réaction.
- L'enregistrement des meilleurs scores.

Les fonctions ticks_ms() et ticks_diff() permettent de gérer les temporisations sans utiliser de longues attentes bloquantes.

Un anti-rebond logiciel de 20 ms est utilisé pour éviter les appuis multiples involontaires.

## 9. Gestion des erreurs

Le programme détecte les situations suivantes :

- Appui avant le signal de départ.
- Dépassement du temps maximal autorisé.
- Erreur matérielle de communication détectée pendant le fonctionnement.

En cas d'erreur matérielle détectée dans la boucle principale, le programme affiche un message dans la console, désactive la DEL et le buzzer, puis arrête son exécution.

## 10. Difficultés rencontrées

Lors du développement, j'ai rencontré plusieurs difficultés :

- Le pilote SSD1306 n'était pas installé sur l'Arduino.
- Les fichiers du projet n'étaient pas correctement transférés depuis VS Code vers la carte.
- La configuration de Git sur Windows empêchait initialement l'utilisation des commandes Git.

Ces problèmes ont été résolus en ajoutant le fichier ssd1306.py, en synchronisant les fichiers avec Pymakr, en redémarrant l'Arduino et en corrigeant la configuration du PATH de Windows.

## 11. Tests d'intégration

| Fonctionnalité | Résultat |
|---|---|
| Affichage du menu | Réussi |
| Sélection de la difficulté | Réussi |
| Démarrage d'une partie | Réussi |
| Délai aléatoire | Réussi |
| Affichage du signal GO | Réussi |
| Mesure du temps de réaction | Réussi |
| Enregistrement du meilleur score | Réussi |
| Détection des faux départs | Réussi |
| Détection du dépassement du temps | Réussi |
| Rétroaction sonore | Réussi |

Tous les tests fonctionnels du jeu ont été réalisés avec succès sur le montage.

## 12. Organisation des fichiers

| Fichier | Description |
|---|---|
| main.py | Programme principal du jeu |
| ssd1306.py | Pilote de l'écran OLED |
| boot.py | Fichier de démarrage |
| README.md | Documentation du projet |

## 13. Instructions d'utilisation

1. Alimenter l'Arduino Nano ESP32.
2. Sélectionner la difficulté avec le potentiomètre.
3. Appuyer sur le bouton pour commencer une partie.
4. Attendre l'apparition du message GO.
5. Appuyer le plus rapidement possible.
6. Consulter le temps de réaction et le meilleur score.
7. Appuyer de nouveau pour revenir au menu.

## 14. Limites du projet

Les meilleurs scores sont enregistrés dans la mémoire vive de l'Arduino. Ils sont donc réinitialisés lorsque la carte redémarre.

Le rafraîchissement de l'écran OLED peut également introduire un léger décalage dans la mesure du temps de réaction.

# Documentation de l'utilisation de l'intelligence artificielle

## Outil utilisé

ChatGPT – OpenAI

## Utilisation

J'ai utilisé ChatGPT comme outil d'assistance pendant la réalisation de mon projet Reflex Challenge.

ChatGPT m'a principalement aidé à :

- Développer et organiser le code MicroPython.
- Générer des portions de code pour les différents composants.
- Corriger les erreurs rencontrées pendant la programmation.
- Comprendre le fonctionnement de certaines instructions.
- Intégrer les différents composants dans le programme principal.
- Résoudre les problèmes liés à l'écran OLED.
- Organiser et rédiger le fichier README.md.

## Travail personnel

J'ai réalisé les branchements physiques des composants, transféré les programmes sur l'Arduino et effectué les tests individuels ainsi que les tests d'intégration.

J'ai vérifié le fonctionnement des solutions proposées par ChatGPT directement sur mon matériel.

J'ai également réalisé le dépôt du projet sur GitHub.

L'intelligence artificielle a donc servi d'outil d'assistance à la programmation, à la résolution de problèmes et à l'organisation de la documentation.

# Conclusion

Ce projet m'a permis de mettre en pratique les connaissances acquises dans le cours de Programmation de plateformes embarquées.

J'ai utilisé des entrées analogiques et numériques, une sortie PWM, une sortie numérique ainsi que la communication I2C.

J'ai également appris à intégrer plusieurs composants dans un même programme, à gérer différents états de fonctionnement et à utiliser des temporisations non bloquantes.

Le résultat est un jeu de réflexes fonctionnel permettant de mesurer le temps de réaction d'un joueur avec deux niveaux de difficulté.
