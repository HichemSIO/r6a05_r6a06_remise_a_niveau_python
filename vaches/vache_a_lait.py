from typing import Any, Optional
from vaches.vache import Vache
from vaches.exceptions import InvalidVacheException

class VacheALait(Vache):

    RENDEMENT_LAIT = 1.1
    PRODUCTION_LAIT_MAX = 40.0

    def __init__(self, petitNom: str, age: int = 0, poids: float = 0.0):

        super().__init__(petit_nom=petitNom, age=age, poids=poids)


        self._lait_disponible = 0.0
        self._lait_total_produit = 0.0
        self._lait_total_traite = 0.0


    @property
    def lait_disponible(self) -> float:
        return self._lait_disponible

    @property
    def lait_total_produit(self) -> float:
        return self._lait_total_produit

    @property
    def lait_total_traite(self) -> float:
        return self._lait_total_traite



    def _calculer_lait(self, panse_avant: float) -> float:
        """Calcule la production potentielle basée sur la panse."""
        return panse_avant * VacheALait.RENDEMENT_LAIT

    def _stocker_lait(self, lait: float):
        """Vérifie la capacité du pis et stocke le lait produit."""
        if self._lait_disponible + lait > VacheALait.PRODUCTION_LAIT_MAX:
            raise InvalidVacheException(
                f"La production dépasse la capacité maximale ({VacheALait.PRODUCTION_LAIT_MAX} L)."
            )

        self._lait_disponible += lait
        self._lait_total_produit += lait



    def traire(self, litres: float) -> float:
        """Réalise la traite de la vache."""
        if litres <= 0:
            raise InvalidVacheException("La quantité à traire doit être positive.")

        if litres > self._lait_disponible:
            raise InvalidVacheException(
                f"Pas assez de lait disponible ! (Demande: {litres}L, Dispo: {self._lait_disponible}L)"
            )

        self._lait_disponible -= litres
        self._lait_total_traite += litres
        return litres



    def __str__(self) -> str:

        base_str = super().__str__()
        return (f"{base_str}\n"
                f"Lait disponible : {self._lait_disponible} L\n"
                f"Lait total trait : {self._lait_total_traite} L")