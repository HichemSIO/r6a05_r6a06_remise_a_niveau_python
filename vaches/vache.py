from typing import Any, Optional
from vaches.exceptions import InvalidVacheException

class Vache:
    # Constantes de classe
    AGE_MAX = 25
    POIDS_MAX = 1200.0
    PANSE_MAX = 200.0
    POIDS_MIN_PANSE = 2.0
    RENDEMENT_RUMINATION = 0.25
    AGE_NAISSANCE= 0
    RENDEMENT_RUMINATION=0.25

    NEXT_ID = 1

    def __init__(self, petit_nom: str, poids: float = 0.0):
        self._petit_nom = petit_nom
        self._age = self.AGE_NAISSANCE
        self._poids = poids
        self._panse = 0.0

        self._id = Vache.NEXT_ID
        Vache.NEXT_ID += 1

        self._valider_etat()

    @property
    def id(self) -> int:
        return self._id

    @property
    def petit_nom(self) -> str:
        return self._petit_nom

    @property
    def poids(self) -> float:
        return self._poids

    @poids.setter
    def poids(self, valeur: float):
        self._poids = valeur

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, valeur: int):
        self._age = valeur

    @property
    def panse(self) -> float:
        return self._panse

    def _valider_etat(self):
        if not self._petit_nom or self._petit_nom.strip() == "":
            raise InvalidVacheException("Le petit nom de la vache ne peut pas être vide.")

        if not (0 <= self._age <= Vache.AGE_MAX):
            raise InvalidVacheException(f"L'âge est invalide : {self._age}")

        if not (0.0 <= self._poids <= Vache.POIDS_MAX):
            raise InvalidVacheException(f"Le poids est invalide : {self._poids}")

    def brouter(self, quantite: float, nourriture: Optional[Any] = None):
        if nourriture is not None:
            raise InvalidVacheException("Une vache basique ne peut pas recevoir une nourriture typée.")
        if quantite <= 0:
            raise InvalidVacheException(f"La quantité doit être positive : {quantite}")
        if self._panse + quantite > Vache.PANSE_MAX:
            raise InvalidVacheException(f"La panse dépasse le maximum autorisé.")
        self._panse += quantite

    def ruminer(self):
        if self._panse <= 0:
            raise InvalidVacheException("Rien à ruminer.")

        panse_avant = self._panse
        gain = panse_avant * Vache.RENDEMENT_RUMINATION
        self._poids += gain
        self._panse = 0.0

        # Hooks
        self._calculer_lait(panse_avant)
        self._stocker_lait(0.0)

    def vieillir(self):
        self._age += 1
        self._valider_etat()

    def grandir(self, nb_annees: int):
        """Helper pour faire vieillir la vache sur plusieurs années."""
        if nb_annees < 0:
            raise InvalidVacheException("Le nombre d'années ne peut pas être négatif.")
        for _ in range(nb_annees):
            self.vieillir()

    def _calculer_lait(self, panse_avant: float) -> float:
        return 0.0

    def _stocker_lait(self, lait: float):
        pass

    def __str__(self) -> str:
        return f"Vache {self._petit_nom} (ID:{self._id}): age={self._age}, poids={self._poids}"