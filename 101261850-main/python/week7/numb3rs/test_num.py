from num import validate


def test_validate():
    assert validate("1.1.1.1") == True
    assert validate("256.324.1.4") == False

