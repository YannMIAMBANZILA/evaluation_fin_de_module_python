from app.classes.MagicienBlanc import MagicienBlanc
from app.classes.RoiSorcier import RoiSorcier
import random

def afficher_etat(joueur):
    # Affiche la vie restante et l'expérience de chaque joueur
    print(f"{joueur.nom}: Vie = {joueur.vie - joueur.degats}, Expérience = {joueur.experience}")

def main():
    magicien = MagicienBlanc()
    roi = RoiSorcier()

    # Début du combat
    att = magicien
    defd = roi

    while magicien.degats < magicien.vie and roi.degats < roi.vie:
        # Choix aléatoire d'une frappe possible
        attaque = random.choice(list(att.frappes.keys()))
        print(f"{att.nom} attaque {defd.nom} avec {attaque} !")
        att.frappe(defd, attaque)
        afficher_etat(defd)
        print("---")
        # Changer de tour
        att, defd = defd, att

    # Fin de partie et annonce du vainqueur
    if magicien.degats >= magicien.vie:
        print("Le Roi Sorcier a remporté le combat !")
    else:
        print("Le Magicien Blanc a remporté le combat !")

if __name__ == "__main__":
    main()
