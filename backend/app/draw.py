"""The Secret Santa draw: who gives a gift to whom."""

import random


def _key(name: str) -> str:
    return " ".join(name.split()).casefold()


def draw(names: list[str], rng: random.Random | None = None) -> dict[str, str]:
    """Return giver -> receiver for everyone in names.

    Nobody draws themselves, everyone gives and gets exactly one gift,
    and no two people draw each other.
    """
    cleaned = [" ".join(n.split()) for n in names]
    if any(not n for n in cleaned):
        raise ValueError("Names can't be empty.")
    if len({_key(n) for n in cleaned}) != len(cleaned):
        raise ValueError("Names can't repeat.")
    if len(cleaned) < 3:
        raise ValueError("At least three people are needed to draw.")
    order = cleaned[:]
    (rng or random.SystemRandom()).shuffle(order)
    # One cycle through everyone: no self-draws and no swapped pairs when n >= 3.
    return {giver: order[(i + 1) % len(order)] for i, giver in enumerate(order)}
