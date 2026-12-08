
from machine import Pin, ADC, PWM, SoftI2C
from time import ticks_ms, ticks_diff, sleep_ms
from random import randint
from ssd1306 import SSD1306_I2C
import json
import os

# ==========================================
# CONFIGURATION DES COMPOSANTS
# ==========================================

# Potentiometre
pot = ADC(Pin(1))
pot.atten(ADC.ATTN_11DB)

# Bouton-poussoir
bouton = Pin(5, Pin.IN, Pin.PULL_UP)

# DEL integree
led = Pin(48, Pin.OUT)
led.value(0)

# Buzzer passif
buzzer = PWM(Pin(7))
buzzer.freq(2000)
buzzer.duty_u16(65535)

# Ecran OLED
i2c = SoftI2C(
    sda=Pin(11),
    scl=Pin(12),
    freq=400000
)

oled = SSD1306_I2C(128, 64, i2c)

# ==========================================
# VARIABLES DU JEU
# ==========================================

etat = "ATTENTE"

mode = "Facile"
temps_max = 1000

records = {
    "Facile": None,
    "Moyen": None,
    "Difficile": None
}

debut_attente = 0
debut_reaction = 0
delai = 0

# Variables du bouton
ancien_bouton = bouton.value()
bouton_stable = ancien_bouton
dernier_changement = ticks_ms()

# Lecture du potentiometre
derniere_lecture = ticks_ms()

# Variables du buzzer
son_actif = False
debut_son = 0
duree_son = 0

# Variables de l'animation
debut_animation = 0
derniere_image = -1
derniere_note = -1
temps_record = 0

# Melodie de victoire
melodie = [523, 659, 784, 1047, 784, 1047]

# ==========================================
# SAUVEGARDE DES RECORDS
# ==========================================

def sauvegarder_records():
    try:
        # Ecriture dans un fichier temporaire
        with open("records.tmp", "w") as fichier:
            json.dump(records, fichier)

        # Remplacement du fichier de sauvegarde
        os.rename("records.tmp", "records.json")

        print("Records sauvegardes")

    except OSError as erreur:
        print("Erreur de sauvegarde :", erreur)


def charger_records():
    try:
        with open("records.json", "r") as fichier:
            donnees = json.load(fichier)

        if not isinstance(donnees, dict):
            return

        for difficulte in records:
            valeur = donnees.get(difficulte)

            if isinstance(valeur, int) and valeur >= 0:
                records[difficulte] = valeur

        print("Records charges :", records)

    except (OSError, ValueError):
        print("Aucun record sauvegarde valide")

# ==========================================
# GESTION DE L'ECRAN OLED
# ==========================================

def afficher(*lignes):
    oled.fill(0)

    for i, ligne in enumerate(lignes):
        oled.text(str(ligne)[:16], 0, i * 12)

    oled.show()


def texte_centre(texte, y):
    x = max(0, (128 - len(texte) * 8) // 2)
    oled.text(texte, x, y)

# ==========================================
# GESTION DE LA DIFFICULTE
# ==========================================

def lire_difficulte():
    global mode, temps_max

    valeur = pot.read_u16()

    if valeur < 21845:
        mode = "Facile"
        temps_max = 1000

    elif valeur < 43690:
        mode = "Moyen"
        temps_max = 750

    else:
        mode = "Difficile"
        temps_max = 500


def texte_record():
    record = records[mode]

    if record is None:
        return "Record: --"

    return "Record: " + str(record) + "ms"


def afficher_menu():
    afficher(
        "REFLEX CHALLENGE",
        "Mode: " + mode,
        "Max: " + str(temps_max) + "ms",
        texte_record(),
        "Appuie: jouer"
    )

# ==========================================
# GESTION DU BOUTON
# ==========================================

def lire_bouton():
    global ancien_bouton
    global bouton_stable
    global dernier_changement

    valeur = bouton.value()
    maintenant = ticks_ms()

    if valeur != ancien_bouton:
        ancien_bouton = valeur
        dernier_changement = maintenant

    # Anti-rebond de 20 ms
    if ticks_diff(maintenant, dernier_changement) >= 20:

        if valeur != bouton_stable:
            bouton_stable = valeur

            if valeur == 0:
                return dernier_changement

    return None

# ==========================================
# GESTION DU BUZZER
# ==========================================

def jouer_son(frequence, duree):
    global son_actif
    global debut_son
    global duree_son

    buzzer.freq(frequence)
    buzzer.duty_u16(32768)

    debut_son = ticks_ms()
    duree_son = duree
    son_actif = True


def gerer_son():
    global son_actif

    if son_actif:

        if ticks_diff(ticks_ms(), debut_son) >= duree_son:
            buzzer.duty_u16(65535)
            son_actif = False

# ==========================================
# COMMENCER UNE PARTIE
# ==========================================

def commencer_partie():
    global etat
    global debut_attente
    global delai

    lire_difficulte()

    afficher(
        "PREPARATION",
        "Mode: " + mode,
        "",
        "Attends...",
        "Ne pas appuyer"
    )

    led.value(1)

    # Delai aleatoire de 2 a 6 secondes
    delai = randint(2000, 6000)

    debut_attente = ticks_ms()
    etat = "PREPARATION"

# ==========================================
# SIGNAL DE DEPART
# ==========================================

def signal_depart():
    global etat
    global debut_reaction

    # Fond lumineux et texte noir
    oled.fill(1)

    oled.text("GO !!!", 40, 20, 0)
    oled.text("APPUIE VITE", 20, 40, 0)

    oled.show()

    debut_reaction = ticks_ms()
    etat = "REACTION"

# ==========================================
# DESSIN DU TROPHEE
# ==========================================

def dessiner_trophee():

    # Partie principale
    oled.fill_rect(49, 5, 30, 20, 1)

    # Poignees
    oled.rect(40, 8, 10, 14, 1)
    oled.rect(78, 8, 10, 14, 1)

    # Partie inferieure
    oled.fill_rect(53, 25, 22, 4, 1)

    # Pied du trophee
    oled.fill_rect(61, 29, 6, 10, 1)

    # Base
    oled.fill_rect(49, 39, 30, 4, 1)

    # Numero 1
    oled.text("1", 60, 11, 0)

    texte_centre("BRAVO !", 52)

# ==========================================
# DESSIN DES CONFETTIS
# ==========================================

def dessiner_confettis(image):

    for i in range(30):

        x = (i * 37 + image * 3) % 127
        y = (i * 17 + image * 5) % 63

        oled.fill_rect(x, y, 2, 2, 1)

# ==========================================
# DEMARRAGE DE L'ANIMATION
# ==========================================

def commencer_animation(temps):
    global etat
    global debut_animation
    global derniere_image
    global derniere_note
    global temps_record
    global son_actif

    temps_record = temps

    debut_animation = ticks_ms()

    derniere_image = -1
    derniere_note = -1

    son_actif = False

    buzzer.duty_u16(65535)

    etat = "ANIMATION_RECORD"

# ==========================================
# ANIMATION DU NOUVEAU RECORD
# ==========================================

def gerer_animation():
    global etat
    global derniere_image
    global derniere_note

    ecoule = ticks_diff(ticks_ms(), debut_animation)

    # Fin de l'animation apres 4 secondes
    if ecoule >= 4000:

        led.value(0)
        buzzer.duty_u16(65535)

        afficher(
            "NOUVEAU RECORD!",
            "Temps: " + str(temps_record) + "ms",
            "Mode: " + mode,
            texte_record(),
            "Appuie: menu"
        )

        etat = "RESULTAT"
        return

    # Clignotement de la DEL
    led.value((ecoule // 100) % 2)

    # Melodie de victoire
    note = ecoule // 300

    if note != derniere_note:

        derniere_note = note

        if note < len(melodie):

            buzzer.freq(melodie[note])
            buzzer.duty_u16(32768)

        else:
            buzzer.duty_u16(65535)

    # Rafraichissement toutes les 100 ms
    image = ecoule // 100

    if image == derniere_image:
        return

    derniere_image = image

    oled.fill(0)

    # Confettis pendant toute l'animation
    dessiner_confettis(image)

    # Premiere partie : trophee
    if ecoule < 500:

        oled.fill_rect(34, 2, 60, 46, 0)
        oled.fill_rect(32, 49, 64, 15, 0)

        dessiner_trophee()

    # Deuxieme partie : texte clignotant
    else:

        oled.fill_rect(20, 10, 88, 44, 0)

        if (ecoule // 250) % 2 == 0:

            texte_centre("NOUVEAU", 16)
            texte_centre("RECORD !", 28)

        texte_centre(str(temps_record) + " ms", 44)

    oled.show()

# ==========================================
# AFFICHAGE DU RESULTAT
# ==========================================

def afficher_resultat(temps):
    global etat

    record = records[mode]

    nouveau_record = record is None or temps < record

    # Si le joueur bat son record
    if nouveau_record:

        records[mode] = temps

        sauvegarder_records()

        commencer_animation(temps)

        return

    # Si le joueur ne bat pas son record
    led.value(0)

    afficher(
        "BRAVO !",
        "Temps: " + str(temps) + "ms",
        texte_record(),
        "",
        "Appuie: menu"
    )

    jouer_son(3000, 200)

    etat = "RESULTAT"

# ==========================================
# GESTION DES ECHECS
# ==========================================

def afficher_echec(message):
    global etat

    led.value(0)

    afficher(
        "ECHEC !",
        message,
        texte_record(),
        "",
        "Appuie: menu"
    )

    # Son grave
    jouer_son(1000, 500)

    etat = "ECHEC"

# ==========================================
# GESTION DES SIX ETATS DU JEU
# ==========================================

def gerer_jeu():
    global etat
    global derniere_lecture

    appui = lire_bouton()
    maintenant = ticks_ms()

    # --------------------------------------
    # ETAT 1 : ATTENTE
    # --------------------------------------

    if etat == "ATTENTE":

        if ticks_diff(maintenant, derniere_lecture) >= 100:

            ancien_mode = mode

            lire_difficulte()

            if ancien_mode != mode:
                afficher_menu()

            derniere_lecture = maintenant

        if appui is not None:
            commencer_partie()

    # --------------------------------------
    # ETAT 2 : PREPARATION
    # --------------------------------------

    elif etat == "PREPARATION":

        if appui is not None:
            afficher_echec("Faux depart !")

        elif ticks_diff(maintenant, debut_attente) >= delai:

            if bouton.value() == 0:
                afficher_echec("Faux depart !")

            else:
                signal_depart()

    # --------------------------------------
    # ETAT 3 : REACTION
    # --------------------------------------

    elif etat == "REACTION":

        if appui is not None:

            temps = ticks_diff(appui, debut_reaction)

            if temps < 0:
                afficher_echec("Faux depart !")

            elif temps <= temps_max:
                afficher_resultat(temps)

            else:
                afficher_echec("Trop lent !")

        elif ticks_diff(maintenant, debut_reaction) > temps_max + 20:

            afficher_echec("Trop lent !")

    # --------------------------------------
    # ETAT 4 : ANIMATION DU RECORD
    # --------------------------------------

    elif etat == "ANIMATION_RECORD":

        gerer_animation()

    # --------------------------------------
    # ETATS 5 ET 6 : RESULTAT OU ECHEC
    # --------------------------------------

    elif etat == "RESULTAT" or etat == "ECHEC":

        if appui is not None:

            etat = "ATTENTE"

            lire_difficulte()
            afficher_menu()

# ==========================================
# INITIALISATION DU SYSTEME
# ==========================================

charger_records()

lire_difficulte()

afficher_menu()

# ==========================================
# BOUCLE PRINCIPALE
# ==========================================

while True:

    try:

        gerer_son()
        gerer_jeu()

    except OSError as erreur:

        print("Erreur materielle :", erreur)

        led.value(0)
        buzzer.duty_u16(65535)

        break

    sleep_ms(1)
