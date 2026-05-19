from modules.calcul import calcul


def test_calcul_nombre_positif():
    assert calcul(2) == 4


def test_calcul_nombre_negatif():
    assert calcul(-3) == 9


def test_calcul_zero():
    assert calcul(0) == 0
