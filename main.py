
from machine import Pin, ADC, PWM, SoftI2C
from time import ticks_ms, ticks_diff, sleep_ms
from random import randint
from ssd1306 import SSD1306_I2C

# =========================
# Configuration des composants
# =========================

pot = ADC(Pin(1))
pot.atten(ADC.ATTN_11DB)

bouton = Pin(5, Pin.IN, Pin.PULL_UP)

led = Pin(48, Pin.OUT)
led.value(0)

buzzer = PWM(Pin(7))
buzzer.freq(2000)
buzzer.duty_u16(65535)

i2c = SoftI2C(
    sda=Pin(11),
    scl=Pin(12),
    freq=400000
)

oled = SSD1306_I2C(128, 64, i2c)

# =========================
# Variables du jeu
# =========================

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

son_actif = False
debut_son = 0
duree_son = 0

ancien_bouton = bouton.value()
bouton_stable = ancien_bouton
dernier_changement = ticks_ms()

derniere_lecture = ticks_ms()

# =========================
# Gestion de l'ecran
# =========================

def afficher(*lignes):
    oled.fill(0)

    for i, ligne in enumerate(lignes):
        oled.text(str(ligne)[:16], 0, i * 12)

    oled.show()

# =========================
# Gestion de la difficulte
# =========================

def lire_difficulte():
    global mode, temps_max

    valeur = pot.read_u16()

    if valeur < 21845:
        mode = "Facile"
        temps_max = 1000

    elif valeur < 43690:
        mode = "Moyen"
        temps_max = 500

    else:
        mode = "Difficile"
        temps_max = 250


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

# =========================
# Gestion du bouton
# =========================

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

# =========================
# Gestion du buzzer
# =========================

def jouer_son(frequence, duree):
    global son_actif, debut_son, duree_son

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

# =========================
# Commencer une partie
# =========================

def commencer_partie():
    global etat, debut_attente, delai

    lire_difficulte()

    afficher(
        "PREPARATION",
        "Mode: " + mode,
        "",
        "Attends...",
        "Ne pas appuyer"
    )

    led.value(1)

    # Delai aleatoire entre 2 et 5 secondes
    delai = randint(2000, 5000)

    debut_attente = ticks_ms()
    etat = "PREPARATION"

# =========================
# Signal de depart
# =========================

def signal_depart():
    global etat, debut_reaction

    # Ecran lumineux avec texte noir
    oled.fill(1)

    oled.text("GO !!!", 40, 20, 0)
    oled.text("APPUIE VITE", 20, 40, 0)

    oled.show()

    debut_reaction = ticks_ms()
    etat = "REACTION"

# =========================
# Affichage du resultat
# =========================

def afficher_resultat(temps):
    global etat

    record = records[mode]

    nouveau_record = record is None or temps < record

    if nouveau_record:
        records[mode] = temps

    led.value(0)

    afficher(
        "NOUVEAU RECORD!" if nouveau_record else "BRAVO !",
        "Temps: " + str(temps) + "ms",
        texte_record(),
        "",
        "Appuie: menu"
    )

    # Son aigu pour une reussite
    jouer_son(3000, 200)

    etat = "RESULTAT"

# =========================
# Gestion des echecs
# =========================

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

    # Son grave pour un echec
    jouer_son(1000, 500)

    etat = "ECHEC"

# =========================
# Logique principale du jeu
# =========================

def gerer_jeu():
    global etat, derniere_lecture

    appui = lire_bouton()
    maintenant = ticks_ms()

    # Etat 1 : menu principal

    if etat == "ATTENTE":

        if ticks_diff(maintenant, derniere_lecture) >= 100:

            ancien_mode = mode

            lire_difficulte()

            if ancien_mode != mode:
                afficher_menu()

            derniere_lecture = maintenant

        if appui is not None:
            commencer_partie()

    # Etat 2 : preparation

    elif etat == "PREPARATION":

        if appui is not None:
            afficher_echec("Faux depart !")

        elif ticks_diff(maintenant, debut_attente) >= delai:

            if bouton.value() == 0:
                afficher_echec("Faux depart !")

            else:
                signal_depart()

    # Etat 3 : reaction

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

    # Etats 4 et 5 : resultat ou echec

    elif etat == "RESULTAT" or etat == "ECHEC":

        if appui is not None:

            etat = "ATTENTE"

            lire_difficulte()
            afficher_menu()

# =========================
# Initialisation
# =========================

lire_difficulte()
afficher_menu()

# =========================
# Boucle principale
# =========================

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
