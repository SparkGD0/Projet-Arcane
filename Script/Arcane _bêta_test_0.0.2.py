# Vérification
print("Le programme est lancer !")

# Importation
import keyboard
import random

#Lancement
print(" ")
home = input("Lancer le programme Arcane.py Bêta test 0.0.2. ")
print(" ")
utilisateur = input("Quel est ton nom ? ")

if home.strip().lower() == "oui":
    print(" ")
    print(f"Bienvenue dans le programme Arcane.py Bêta test 0.0.2, {utilisateur} !")
    print(" ")
    print("      0")
    print("     0 0")
    print("    0   0")
    print("   0     0")
    print("  0       0")
    print(" 0         0")
    print("0000     0000")

# Variables
    xktl = False
    inventaire = "rien"

# Fonction  exécutée quand A est pressée
    def touche_a(event):
        print("La touche A a été pressée, le programe fonctionne.")

# Fonction exécutée quand M est pressée
    def touche_m(event):
        print(" ")
        print(f"bienvenue dans le menu, {utilisateur}!")

# Fonction exécutée quand settings est appelé
    def parametres():
        global utilisateur
        print(" ")
        print(f"Bienvenue dans les paramètres, {utilisateur}!")
        print(" ")
        print("que veux tu faire ?")
        print("1. changer le nom de l'utilisateur")
        parametre = input("Entrez l'option que vous souhaitez : ")
        if parametre == "1":
            utilisateur = input("Entrez le nouveau nom de l'utilisateur : ")
            print(f"Le nom de l'utilisateur a été changé en {utilisateur}.")

# Fonction exécutée quand le code xktl est entré
    def code_xktl():
        global xktl
        xktl = True
        print(" ")
        print("code : xktl entré")

# Fonction exécutée la touche E est pressée avec xktl = true
    def touche_e(event):
        if xktl == True:
            print(inventaire)

# Fonction Terminal xktl
    def terminal_xktl(event):
        if xktl == True:
            print(" ")
            terminalxktl = input("Terminal-xktl > ")
            if terminalxktl == "impr(Hello World !)":
                print("Hello World !")
            else:
                print("aucune commande trouvé")

# Fonction exécutée quand le jeu "Nombre mystère" est activé
    def jeu_nombre_mystere():
        print(" ")
        print("Bienvenue dans le jeu du nombre mystère !")
        print(" ")
        print("Je pense à un nombre entre 1 et 100. Devine lequel !")
        nombre_mystere = random.randint(1, 100)
        essais = 0
        while True:
            essai = input("Entrez votre essai : ")
            essais += 1
            if not essai.isdigit():
                print("Veuillez entrer un nombre valide.")
                continue
            essai = int(essai)
            if essai < nombre_mystere:
                print("C'est plus grand !")
            elif essai > nombre_mystere:
                print("C'est plus petit !")
            else:
                print(f"Félicitations ! Vous avez trouvé le nombre mystère {nombre_mystere} en {essais} essais.")
                break

# Écoute les touches en continue
    keyboard.on_press_key("a", touche_a)
    keyboard.on_press_key("m", touche_m)
    keyboard.on_press_key("e", touche_e)
    keyboard.on_press_key("p", terminal_xktl)
    keyboard.add_word_listener("xktl", code_xktl, triggers=["enter"])
    keyboard.add_word_listener("nb", jeu_nombre_mystere, triggers=["enter"])
    keyboard.add_word_listener("settings", parametres,triggers=["enter"])

    print(" ")
    print("Appuie sur A pour afficher un message.")
    print("Appuie sur M pour afficher les options de menu")
    print("Appuie sur Échap pour arrêter.")
    print("Ecris 'settings' pour accéder aux paramètres.")

# Garde le programme actif jusqu'à Échap
    keyboard.wait("esc")

# Arrêt du programme
    print("Le programme Arcane.py Bêta test 0.0.2 est arrêté.")

else:
    print("fermeture du programme Arcane.py Bêta test 0.0.2.")