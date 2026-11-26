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

## 10. Utilisation de l’intelligence artificielle

ChatGPT a été utilisé pour aider à choisir le projet, identifier les composants nécessaires et préparer le plan de conception.
