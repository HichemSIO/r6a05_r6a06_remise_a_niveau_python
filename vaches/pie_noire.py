from typing import Any, Optional, Dict
from vaches.vache_a_lait import VacheALait
from vaches.exceptions import InvalidVacheException

from nourriture.TypeNourriture import TypeNourriture
class PieNoire(VacheALait):

    COEFFICIENT_NUTRITIONNEL = {
        TypeNourriture.HERBE: 1.2,
        TypeNourriture.FOIN: 1.0,
        TypeNourriture.CEREALES: 1.5,
        TypeNourriture.MARGUERITE: 2.0
    }

    def __init__(self, petit_nom: str, poids: float = 0.0, age: int = 0,
                 nb_taches_blanches: int = 0, nb_taches_noires: int = 0):

        super().__init__(petitNom=petit_nom, age=age, poids=poids)

        self._nb_taches_blanches = nb_taches_blanches
        self._nb_taches_noires = nb_taches_noires
        self._ration: Dict[TypeNourriture, float] = {}


        self._valider_etat_pie_noire()

    @property
    def nb_taches_blanches(self) -> int:
        return self._nb_taches_blanches

    @property
    def nb_taches_noires(self) -> int:
        return self._nb_taches_noires

    @property
    def ration(self) -> Dict[TypeNourriture, float]:

        return self._ration.copy()

    def _valider_etat_pie_noire(self):

        if not isinstance(self._nb_taches_blanches, int) or self._nb_taches_blanches <= 0:
            raise InvalidVacheException("Nombre de taches blanches invalide")
        if not isinstance(self._nb_taches_noires, int) or self._nb_taches_noires <= 0:
            raise InvalidVacheException("Nombre de taches noires invalide")

    def brouter(self, quantite: float, nourriture: Optional[TypeNourriture] = None):

        super().brouter(quantite, nourriture=None)


        if nourriture is not None:
            self._ration[nourriture] = self._ration.get(nourriture, 0.0) + quantite

    def _calculer_lait(self, panse_avant: float) -> float:

        if not self._ration:
            return super()._calculer_lait(panse_avant)


        somme_ponderee = sum(q * self.COEFFICIENT_NUTRITIONNEL.get(t, 1.0)
                             for t, q in self._ration.items())
        return somme_ponderee * VacheALait.RENDEMENT_LAIT

    def _post_rumination(self, panse_avant: float, lait: float):

        self._ration.clear()

    def __str__(self) -> str:
        base = super().__str__()
        return f"Race: Pie Noire (Taches: B={self._nb_taches_blanches}, N={self._nb_taches_noires})\n{base}"