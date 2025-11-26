from abc import ABC, abstractmethod

class Personnage(ABC):
    def __init__(self, nom, frappes):
        self.__nom = nom
        self.__vie = 100
        self.__frappes = frappes
        self.__experience = 0
        self.__degats = 0
        self.tour = None  # Public

    @property
    def nom(self):
        return self.__nom

    @property
    def vie(self):
        return self.__vie

    @vie.setter
    def vie(self, v):
        if v < 0: raise ValueError("La vie doit être positive")
        self.__vie = v

    @property
    def frappes(self):
        # Getter permettant d'accéder à la liste des frappes
        return self.__frappes

    @property
    def experience(self):
        return self.__experience

    @experience.setter
    def experience(self, e):
        if e < 0: raise ValueError("L'expérience doit être positive")
        self.__experience = e

    @property
    def degats(self):
        return self.__degats

    @degats.setter
    def degats(self, d):
        if d < 0: raise ValueError("Les dégâts doivent être positifs")
        self.__degats = d

    @abstractmethod
    def frappe(self, cible, frappe_type):
        pass

    @abstractmethod
    def esquive(self)-> bool:
        pass

    @abstractmethod
    def recoit_degat(self, adversaire, force):
        pass
