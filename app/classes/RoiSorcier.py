from .personnage import Personnage
import random

class RoiSorcier(Personnage):
    def __init__(self):
        frappes = {
            'ondechoc': {'force': 15, 'exp': 5},
            'spiritombe': {'force': 30, 'exp': 10}
        }
        super().__init__("Roi Sorcier", frappes)
        self.tour = 'joueur2'

    def frappe(self, cible, frappe_type):
        frappe = self.frappes[frappe_type]
        if not cible.esquive():
            cible.recoit_degat(self, frappe['force'])
            self.experience += frappe['exp']

    def esquive(self):
        # 30% de chance
        return random.random() < 0.3

    def recoit_degat(self, adversaire, force):
        self.degats += force + adversaire.experience
