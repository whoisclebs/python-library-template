"""Greets people. Replace this example with your library."""

__all__ = ["greet"]


def greet(name: str) -> str:
    """Return a greeting for ``name``, without the spaces around it.

    Raises ``ValueError`` when the name is empty.
    """
    name = name.strip()
    if not name:
        raise ValueError("the name is empty")
    return f"Hello, {name}!"
