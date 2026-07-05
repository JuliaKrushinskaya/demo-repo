def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    return f"Hello, {name}!"


def shout(name: str) -> str:
    """Return an enthusiastic, uppercase greeting."""
    return f"HELLO, {name.upper()}!"


if __name__ == "__main__":
    print(greet("world"))
    print(shout("world"))
