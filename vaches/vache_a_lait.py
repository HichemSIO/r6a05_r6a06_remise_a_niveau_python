from vaches.vache import Vache
from vaches.exceptions import InvalidVacheException

class VacheALait(Vache):
    # Constantes
    PRODUCTION_LAIT_MAX = 40.0
    RENDEMENT_LAIT = 1.1  # Assure-toi que c'est la bonne valeur pour tes tests

    def __init__(self, petitNom: str, poids: float = 0.0, age: int = 0):
        # 1. Appelle le parent sans l'âge (Refactor Niveau 1)
        super().__init__(petit_nom=petitNom, poids=poids)

        # 2. Utilise ta nouvelle méthode grandir pour régler l'âge
        if age > 0:
            self.grandir(age)

        # 3. Initialisation des compteurs de lait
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

    def _stocker_lait(self, quantite: float):
        """Redéfinition du hook de Vache pour gérer le stockage."""
        if self._lait_disponible + quantite > self.PRODUCTION_LAIT_MAX:
            raise InvalidVacheException("Capacité de production de lait dépassée.")
        self._lait_disponible += quantite
        self._lait_total_produit += quantite

    def _calculer_lait(self, panse_avant: float) -> float:
        """Calcule le lait produit selon le rendement."""
        lait_produit = panse_avant * self.RENDEMENT_LAIT
        self._stocker_lait(lait_produit)
        return lait_produit

    def traire(self, litres: float) -> float:
        if litres <= 0:
            raise InvalidVacheException("La quantité traitée doit être positive.")
        if litres > self._lait_disponible:
            raise InvalidVacheException("Pas assez de lait disponible.")

        self._lait_disponible -= litres
        self._lait_total_traite += litres
        return litres

    def __str__(self) -> str:
        base_str = super().__str__()
        return (f"{base_str}, Lait disponible : {self._lait_disponible} L, "
                f"Lait total trait : {self._lait_total_traite} L")