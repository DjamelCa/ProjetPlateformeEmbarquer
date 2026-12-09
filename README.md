# 🎮 Reflex Challenge

## 👤 Informations générales

- **Étudiant :** Djamel Eddine Benaros
- **Numéro de DA :** 2496189
- **Cours :** 420-314 — Système embarqué interactif
- **Session :** Automne 2026
- **Projet :** Individuel
- **Plateforme :** Arduino Nano ESP32
- **Langage :** MicroPython

---

# 📋 Livrable 1 — Planification du projet

## Présentation du projet

Reflex Challenge est un jeu interactif permettant de mesurer le temps de réaction d'un joueur à l'aide d'un Arduino Nano ESP32.

Le joueur doit attendre l'apparition d'un signal visuel sur un écran OLED avant d'appuyer le plus rapidement possible sur un bouton. Son temps de réaction est ensuite calculé et affiché en millisecondes.

Le projet combine plusieurs composants électroniques afin de créer une expérience interactive, autonome et amusante.

## 🎯 Objectifs

- Mesurer le temps de réaction du joueur.
- Proposer plusieurs niveaux de difficulté.
- Détecter les faux départs.
- Afficher les résultats sur un écran OLED.
- Produire des signaux sonores et lumineux.
- Conserver les meilleurs temps de réaction en mémoire RAM.
- Créer une interface simple et intuitive.

## 🧰 Matériel utilisé

| Composant | Utilité |
|---|---|
| Arduino Nano ESP32 | Contrôle du système |
| Écran OLED SSD1306 128 × 64 | Affichage du jeu et des résultats |
| Potentiomètre | Sélection de la difficulté |
| Bouton-poussoir | Interaction avec le joueur |
| Buzzer passif | Effets sonores |
| LED intégrée | Signal lumineux |
| Breadboard | Connexion des composants |
| Fils Dupont | Branchement électrique |
| Câble USB-C | Alimentation et programmation |
| Carton | Fabrication du boîtier |

## ⚙️ Fonctionnement prévu

1. Le joueur sélectionne une difficulté avec le potentiomètre.
2. Il appuie sur le bouton pour commencer.
3. Le système attend pendant une durée aléatoire.
4. L'écran affiche le signal GO.
5. Le joueur appuie le plus rapidement possible.
6. Le système calcule son temps de réaction.
7. Le résultat est affiché à l'écran.
8. Si le joueur appuie trop tôt, un faux départ est détecté.

## 🆕 Nouveau composant

Le nouveau composant principal utilisé dans ce projet est un écran OLED SSD1306.

Cet écran communique avec l'Arduino grâce au protocole I2C. Il permet d'afficher du texte, des résultats, des menus et des animations.

---

# 🔌 Livrable 2 — Tests individuels des composants

Avant d'intégrer tous les composants dans le programme principal, chaque composant a été testé individuellement.

## 1. Potentiomètre

Le potentiomètre est utilisé comme entrée analogique.

Il permet de sélectionner le niveau de difficulté en fonction de sa position.

### Test réalisé

Lecture des valeurs analogiques dans le terminal MicroPython.

### Résultat

Les valeurs changent correctement lorsque le potentiomètre est tourné.

- Valeur minimale : environ 0
- Valeur maximale sur 12 bits : 4095
- Valeur maximale avec read_u16() : 65535

**Statut : ✅ Fonctionnel**

## 2. Bouton-poussoir

Le bouton-poussoir est utilisé comme entrée numérique.

Il permet de commencer une partie et de mesurer le temps de réaction du joueur.

La résistance interne PULL_UP est utilisée afin d'obtenir un état stable lorsque le bouton n'est pas enfoncé.

| État | Valeur |
|---|---|
| Bouton relâché | 1 |
| Bouton enfoncé | 0 |

**Statut : ✅ Fonctionnel**

## 3. Écran OLED

L'écran OLED est utilisé pour afficher les informations du jeu.

Un test de communication I2C a été effectué afin de détecter son adresse.

Adresse détectée : 0x3C (60 en décimal).

L'affichage de texte et des animations a également été testé.

**Statut : ✅ Fonctionnel**

## 4. Buzzer passif

Le buzzer est contrôlé à l'aide du PWM.

Plusieurs fréquences ont été testées afin de produire différents sons.

Le buzzer permet de distinguer :

- Une réaction réussie.
- Un faux départ.
- Un dépassement du temps maximal.
- Un nouveau record.

**Statut : ✅ Fonctionnel**

## 5. LED intégrée

La LED intégrée de l'Arduino est utilisée comme sortie numérique.

Elle permet de fournir un signal lumineux et de clignoter pendant l'animation de victoire.

**Statut : ✅ Fonctionnel**

## 📊 Résumé des tests

| Composant | Type | Résultat |
|---|---|---|
| Potentiomètre | Entrée analogique | ✅ |
| Bouton-poussoir | Entrée numérique | ✅ |
| Écran OLED | Sortie I2C | ✅ |
| Buzzer | Sortie PWM | ✅ |
| LED intégrée | Sortie numérique | ✅ |

---

# 🧩 Livrable 3 — Intégration du système

## Intégration des composants

Après les tests individuels, tous les composants ont été intégrés dans un seul programme principal.

Le système permet de sélectionner une difficulté, de commencer une partie, de mesurer le temps de réaction et d'afficher le résultat.

## 🎚️ Niveaux de difficulté

Le potentiomètre permet de sélectionner trois niveaux.

| Difficulté | Temps maximal |
|---|---:|
| 🟢 Facile | 1000 ms |
| 🟡 Moyen | 750 ms |
| 🔴 Difficile | 500 ms |

La difficulté est déterminée à partir de la valeur analogique du potentiomètre.

| Valeur analogique sur 16 bits | Difficulté |
|---|---|
| 0 à 21844 | Facile |
| 21845 à 43689 | Moyen |
| 43690 à 65535 | Difficile |

## 🔄 Machine à états

Le programme utilise une machine à états afin d'organiser les différentes étapes du jeu.

| État | Description |
|---|---|
| ATTENTE | Menu principal et sélection de la difficulté |
| PREPARATION | Attente du signal de départ |
| REACTION | Mesure du temps de réaction |
| RESULTAT | Affichage du résultat |
| ECHEC | Faux départ ou dépassement du temps |
| ANIMATION_RECORD | Animation lors d'un nouveau record |

### Déroulement d'une partie

```mermaid
flowchart TD
    A[Menu principal] --> B[Appui sur le bouton]
    B --> C[Attente aleatoire]
    C --> D{Appui trop tot ?}
    D -->|Oui| E[Faux depart]
    D -->|Non| F[Signal GO]
    F --> G{Reaction dans le temps ?}
    G -->|Non| H[Echec]
    G -->|Oui| I{Nouveau record ?}
    I -->|Oui| J[Animation de victoire]
    I -->|Non| K[Resultat]
    J --> K
    K --> A
    E --> A
    H --> A
```

## ⏱️ Gestion du temps

Le programme utilise les fonctions ticks_ms() et ticks_diff() de MicroPython.

Ces fonctions permettent de mesurer le temps sans bloquer le programme pendant les différentes étapes du jeu.

Le délai avant le signal GO est choisi aléatoirement entre 2 et 5 secondes.

Une gestion anti-rebond de 20 millisecondes est également utilisée pour éviter les appuis multiples involontaires.

## 🔊 Rétroactions

Le système utilise trois formes de rétroaction.

| Type | Composant | Utilisation |
|---|---|---|
| Visuelle | Écran OLED | Menu, signal GO, résultats |
| Lumineuse | LED intégrée | Signal et animation |
| Sonore | Buzzer | Réussite, échec et victoire |

---

# 🏆 Livrable final — Version finale du projet

## Fonctionnalités finales

- Sélection de trois niveaux de difficulté.
- Délai de départ aléatoire.
- Mesure du temps de réaction en millisecondes.
- Détection des faux départs.
- Détection des réactions trop lentes.
- Affichage des résultats.
- Conservation des records en mémoire RAM.
- Animation lors d'un nouveau record.
- Effets sonores.
- Clignotement de la LED.
- Gestion des erreurs matérielles.
- Fonctionnement autonome prévu au démarrage.


## 💾 Gestion des records

Les meilleurs temps de réaction sont conservés dans la mémoire RAM de l'Arduino Nano ESP32.

Chaque niveau de difficulté possède son propre record :

- Facile
- Moyen
- Difficile

Lorsqu'un joueur réalise un meilleur temps, le record est automatiquement mis à jour.

Les records sont conservés tant que l'Arduino reste allumé. Ils sont réinitialisés lorsque l'Arduino est éteint ou redémarré.


## 🎉 Animation de victoire

Lorsqu'un joueur réalise un nouveau record, une animation spéciale est déclenchée.

Cette animation comprend :

- Un trophée dessiné sur l'écran OLED.
- Des confettis animés.
- Un message clignotant.
- Une mélodie de victoire.
- Le clignotement de la LED intégrée.
- L'affichage du nouveau temps de réaction.

L'animation dure environ 4 secondes.

Le trophée est affiché pendant les deux premières secondes, puis le nouveau record apparaît.

## 🛡️ Gestion des erreurs

Plusieurs situations sont prises en compte dans le programme :

| Situation | Comportement |
|---|---|
| Appui avant le signal GO | Faux départ |
| Réaction trop lente | Échec |
| Appuis parasites | Filtrage anti-rebond |
| Écran OLED non détecté | Message d'erreur dans le terminal |
| Erreur matérielle pendant le jeu | Arrêt du jeu et désactivation des sorties |

---

# 🔧 Documentation technique

## Branchement final des composants

### Écran OLED SSD1306

| Broche OLED | Arduino Nano ESP32 | GPIO |
|---|---|---:|
| VCC | 3.3V | — |
| GND | GND | — |
| SDA | A1 | 2 |
| SCL | A2 | 3 |

### Potentiomètre

| Broche | Arduino Nano ESP32 | GPIO |
|---|---|---:|
| Patte gauche | GND | — |
| Patte centrale | A0 | 1 |
| Patte droite | 3.3V | — |

### Bouton-poussoir

| Broche | Arduino Nano ESP32 | GPIO |
|---|---|---:|
| Première borne | D2 | 5 |
| Deuxième borne | GND | — |

### Buzzer passif

| Broche | Arduino Nano ESP32 | GPIO |
|---|---|---:|
| VCC | 3.3V | — |
| GND | GND | — |
| Signal | D4 | 7 |

### LED intégrée

| Composant | Arduino Nano ESP32 | GPIO |
|---|---|---:|
| LED intégrée | D13 | 48 |

## 📌 Tableau récapitulatif

| Composant | Broche | GPIO |
|---|---|---:|
| Potentiomètre | A0 | 1 |
| OLED SDA | A1 | 2 |
| OLED SCL | A2 | 3 |
| Bouton | D2 | 5 |
| Buzzer | D4 | 7 |
| LED intégrée | D13 | 48 |

Tous les composants utilisent une masse GND commune.

La breadboard permet de distribuer l'alimentation de 3,3 V et le GND aux différents composants.

## 📂 Structure du projet

| Fichier | Description |
|---|---|
| main.py | Programme principal du jeu |
| boot.py | Configuration du démarrage |
| ssd1306.py | Pilote de l'écran OLED |
| README.md | Documentation du projet |

## 🚀 Installation et démarrage

1. Installer MicroPython sur l'Arduino Nano ESP32.
2. Brancher les composants selon les tableaux précédents.
3. Transférer les fichiers Python sur l'Arduino avec Pymakr.
4. Redémarrer l'Arduino.
5. Sélectionner une difficulté avec le potentiomètre.
6. Appuyer sur le bouton pour commencer une partie.

## 🎮 Comment jouer ?

1. Tourner le potentiomètre pour choisir la difficulté.
2. Appuyer sur le bouton.
3. Attendre l'apparition du signal GO.
4. Appuyer le plus rapidement possible.
5. Consulter son temps de réaction.
6. Essayer de battre son meilleur record.

Attention : un appui avant le signal GO provoque un faux départ.

---

# 🛠️ Difficultés rencontrées et solutions

## Problème de détection de l'écran OLED

Pendant le développement, l'écran OLED n'était plus détecté par l'Arduino.

Le test I2C retournait une liste vide.

### Solutions apportées

- Vérification de l'alimentation.
- Vérification des fils.
- Tests individuels des composants.
- Modification des broches I2C.
- Remplacement des connexions utilisant plusieurs fils.
- Utilisation de la breadboard pour distribuer l'alimentation.

Les broches SDA et SCL ont été déplacées vers A1 et A2.

Après ces modifications, l'écran a été détecté de nouveau à l'adresse 0x3C et le jeu est redevenu fonctionnel.

Une surchauffe de l'écran avait également été observée. Après la modification du câblage, l'écran est redevenu froid. La cause exacte de la surchauffe n'a toutefois pas été confirmée.

## Animation trop rapide

La première version de l'animation de victoire était trop courte pour permettre au joueur de bien voir le trophée.

### Solution

La durée du trophée a été augmentée à 2 secondes et la durée totale de l'animation à 4 secondes.

---

# 📦 Maquette et présentation physique

Le projet prévoit un boîtier en carton inspiré d'une petite borne d'arcade.

La disposition prévue est la suivante :

- Écran OLED placé sur la partie avant.
- Bouton accessible au joueur.
- Potentiomètre accessible pour changer la difficulté.
- Arduino et breadboard placés à l'intérieur.
- Ouverture pour le câble USB-C.
- Ouverture permettant d'entendre le buzzer.

L'objectif est d'obtenir un montage propre, pratique et esthétique.

L'écran devra être vérifié avant son installation définitive dans le boîtier en raison de la surchauffe observée pendant le développement.

---

# ✅ Validation finale

| Test | Résultat |
|---|---|
| Lecture du potentiomètre | ✅ Réussi |
| Sélection des difficultés | ✅ Réussi |
| Détection du bouton | ✅ Réussi |
| Détection de l'écran OLED | ✅ Réussi |
| Affichage du jeu | ✅ Réussi |
| Mesure du temps de réaction | ✅ Réussi |
| Détection des faux départs | ✅ Réussi |
| Détection des réactions trop lentes | ✅ Réussi |
| Fonctionnement du buzzer | ✅ Réussi |
| Fonctionnement de la LED | ✅ Réussi |
| Animation du trophée | ✅ Réussi |
| Intégration des composants | ✅ Réussi |
| Finition du boîtier | À finaliser |

---

# 🤖 Utilisation de l'intelligence artificielle

Dans le cadre de ce projet, j'ai utilisé ChatGPT comme outil d'assistance pour le développement et la documentation.

L'intelligence artificielle m'a aidé à :

- Écrire et améliorer le code MicroPython.
- Organiser les différentes fonctions du programme.
- Mettre en place la machine à états.
- Comprendre la gestion du temps avec ticks_ms() et ticks_diff().
- Ajouter les trois niveaux de difficulté.
- Développer la gestion des records en mémoire RAM.
- Créer l'animation du trophée et des confettis.
- Résoudre les problèmes de communication I2C.
- Identifier les problèmes possibles de branchement.
- Rédiger, structurer et organiser le fichier README.md.

J'ai réalisé les branchements physiques, les tests individuels des composants, le transfert du programme sur l'Arduino et les essais du système complet.

Les suggestions de l'intelligence artificielle ont été adaptées en fonction des résultats obtenus avec le matériel réel.

---

# 📚 Conclusion

Le projet Reflex Challenge m'a permis de mettre en pratique plusieurs notions étudiées dans le cours de système embarqué interactif.

J'ai utilisé des entrées analogiques et numériques, des sorties PWM et numériques, le protocole I2C, une machine à états ainsi que la gestion du temps sans attente bloquante prolongée.

Le projet m'a également permis de développer mes compétences en programmation MicroPython, en branchement électronique et en résolution de problèmes matériels et logiciels.

La version finale du jeu propose trois difficultés, des effets visuels et sonores, une conservation des records en mémoire RAM et une animation de victoire.

---

**Projet réalisé par Djamel Eddine Benaros — Automne 2026**
