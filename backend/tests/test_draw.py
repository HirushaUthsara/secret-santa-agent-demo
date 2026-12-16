"""Approved unit tests for SPEC.md rules 1 to 5."""

import pytest

from app.draw import draw

NAMES = ["Ana", "Ben", "Chen", "Dev", "Eli"]


def test_rule1_nobody_draws_themselves():
    for _ in range(200):
        assert all(giver != receiver for giver, receiver in draw(NAMES).items())


def test_rule2_everyone_gives_one_and_gets_one():
    pairs = draw(NAMES)
    assert sorted(pairs) == sorted(NAMES)
    assert sorted(pairs.values()) == sorted(NAMES)


def test_rule3_no_two_people_swap():
    for _ in range(200):
        pairs = draw(["Ana", "Ben", "Chen", "Dev"])
        assert all(pairs[pairs[giver]] != giver for giver in pairs)


@pytest.mark.parametrize("names", [[], ["Ana"], ["Ana", "Ben"]])
def test_rule4_needs_at_least_three_people(names):
    with pytest.raises(ValueError):
        draw(names)


@pytest.mark.parametrize("names", [["Ana", "Ben", "Ana"], ["Ana", "Ben", " ana "]])
def test_rule5_names_cant_repeat(names):
    with pytest.raises(ValueError):
        draw(names)
