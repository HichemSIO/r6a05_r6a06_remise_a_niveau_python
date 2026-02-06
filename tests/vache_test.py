import pytest

from vaches.exceptions import InvalidVacheException
from vaches.vache import Vache


# -------------------------
# CONSTRUCTION
# -------------------------

def test_should_create_vache_given_valid_state():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)

    # Act
    poids = vache.poids

    # Assert (1 assertion métier)
    assert poids == 450.0
    assert vache.age == 0  # Vérifie que l'âge est bien à 0 par défaut


@pytest.mark.parametrize("petit_nom", ["", "   ", "\n\t"])
def test_should_raise_invalid_vache_exception_given_empty_petit_nom(petit_nom):
    # Arrange / Act / Assert
    with pytest.raises(InvalidVacheException):
        Vache(petit_nom=petit_nom, poids=450.0)


@pytest.mark.parametrize("poids", [-1.0])
def test_should_raise_invalid_vache_exception_given_negative_poids(poids):
    # Arrange / Act / Assert
    with pytest.raises(InvalidVacheException):
        Vache(petit_nom="Marguerite", poids=poids)


# -------------------------
# BROUTER (primaire uniquement)
# -------------------------

def test_should_increase_panse_given_positive_quantity_when_brouter():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.brouter(10.0)  # panse initiale = 10

    # Act
    vache.brouter(5.0)

    # Assert (1 assertion métier)
    assert vache.panse == 15.0


@pytest.mark.parametrize("quantite", [0.0, -1.0])
def test_should_raise_invalid_vache_exception_given_non_positive_quantity_when_brouter(quantite):
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)

    # Act / Assert
    with pytest.raises(InvalidVacheException):
        vache.brouter(quantite)


def test_should_raise_invalid_vache_exception_given_typed_food_when_brouter_on_vache():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.brouter(10.0)

    # Act / Assert
    with pytest.raises(InvalidVacheException):
        vache.brouter(5.0, nourriture="HERBE")  # tout ≠ None doit être refusé


def test_should_allow_brouter_given_quantity_that_reaches_panse_max_exactly():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.brouter(Vache.PANSE_MAX - 5.0)

    # Act
    vache.brouter(5.0)

    # Assert (1 assertion métier)
    assert vache.panse == Vache.PANSE_MAX


def test_should_raise_invalid_vache_exception_given_quantity_that_exceeds_panse_max_when_brouter():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.brouter(Vache.PANSE_MAX - 5.0)

    # Act / Assert
    with pytest.raises(InvalidVacheException):
        vache.brouter(5.0001)


# -------------------------
# RUMINER
# -------------------------

def test_should_empty_panse_given_positive_panse_when_ruminer():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.brouter(10.0)

    # Act
    vache.ruminer()

    # Assert (1 assertion métier)
    assert vache.panse == 0.0


def test_should_increase_poids_given_positive_panse_when_ruminer():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.brouter(20.0)

    # Act
    vache.ruminer()

    # Assert (1 assertion métier)
    assert vache.poids == 450.0 + (Vache.RENDEMENT_RUMINATION * 20.0)


# -------------------------
# VIEILLIR & GRANDIR (BOUCLE)
# -------------------------

def test_should_increase_age_by_one_given_age_below_age_max_when_vieillir():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)

    # Act
    vache.vieillir()

    # Assert
    assert vache.age == 1


def test_should_increase_age_multiple_times_with_grandir_loop():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)

    # Act
    vache.grandir(5)

    # Assert
    assert vache.age == 5


def test_should_raise_invalid_vache_exception_when_grandir_exceeds_max_age():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)

    # Act / Assert
    with pytest.raises(InvalidVacheException):
        vache.grandir(26)


def test_should_raise_invalid_vache_exception_given_age_max_when_vieillir():
    # Arrange
    vache = Vache(petit_nom="Marguerite", poids=450.0)
    vache.grandir(Vache.AGE_MAX)
    # Act / Assert
    with pytest.raises(InvalidVacheException):
        vache.vieillir()

# -------------------------
# HELPER & LIMITES D'ÂGE
# -------------------------

def amener_a_la_limite(vache: Vache):
    """Helper pour amener n'importe quelle vache à l'âge maximum (25 ans)."""
    vache.grandir(Vache.AGE_MAX)

def test_should_reach_limit_age_using_helper():
    # Arrange
    vache = Vache(petit_nom="Ancienne", poids=500.0)

    # Act
    amener_a_la_limite(vache)

    # Assert
    assert vache.age == 25

    with pytest.raises(InvalidVacheException):
        vache.vieillir()

def test_should_fail_when_growing_beyond_limit_from_any_age():
    # Arrange
    vache = Vache(petit_nom="Jeune", poids=400.0)
    vache.grandir(10) # Elle a 10 ans

    # Act / Assert
    with pytest.raises(InvalidVacheException):
        vache.grandir(16)