from hello import greet, reverse_greet


def test_greet_default():
    assert greet() == "Hello, World!"


def test_greet_with_name():
    assert greet("Claude") == "Hello, Claude!"


def test_greet_empty_string():
    assert greet("") == "Hello, !"


def test_reverse_greet():
    assert reverse_greet("Claude") == "Hello, edualC!"


def test_reverse_greet_default():
    assert reverse_greet() == "Hello, dlroW!"
