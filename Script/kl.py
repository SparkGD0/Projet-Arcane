ferme = 1
import random
print("pour afficher les commandes taper commandes pour les afficher")

while ferme < 2:

    terminal = input("")

    if terminal == "commandes":
        print("Commandes disponnibles :")
        print("commande coeur = affichage d'un coeur dans le terminal")
        print("commande star = affiche une étoile dans le terminal")
        print("commande nombre mystère = lance un jeu de devinette dans le terminal")
        print("commande fermeture = ferme le scrypt")

    if terminal == "coeur":
        print(" 000 000 ")
        print("000000000")
        print(" 0000000")
        print("  00000")
        print("   000")

    if terminal == "star":
        print("⭐")

    if terminal == "nombre mystère":
        print("nombre mystère")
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

    if terminal == "fermeture":
        print("le programe se ferme.")
        ferme = 3