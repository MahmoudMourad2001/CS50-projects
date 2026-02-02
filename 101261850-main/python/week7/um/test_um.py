from um import count

def test_basic():
    assert count("hello, um, world") == 1
    assert count("um") == 1
    assert count("um?") == 1
    assert count("um, um, um") == 3

def test_case_insensitive():
    assert count("Um") == 1
    assert count("UM") == 1
    assert count("uM uM Um") == 3

def test_not_substring():
    assert count("yummy") == 0
    assert count("umbrella") == 0
    assert count("album") == 0

def test_mixed_sentences():
    assert count("Um, this is, um, nice!") == 2
    assert count("Well... um... okay.") == 1
    assert count("UM UM um") == 3
