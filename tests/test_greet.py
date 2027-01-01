import pytest

from my_project import greet


def test_greets_without_the_spaces_around_the_name() -> None:
    assert greet("  Ada ") == "Hello, Ada!"


def test_rejects_an_empty_name() -> None:
    with pytest.raises(ValueError, match="empty"):
        greet(" ")
