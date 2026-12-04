import pytest

from stories import generate_ambitions, generate_memorable_day


def test_memorable_day_contains_user_words() -> None:
    story = generate_memorable_day("Mia", "jazz", "Goa", "Sam", "tea", "chips")
    assert "Mia" in story
    assert "jazz" in story
    assert "Goa" in story


def test_ambitions_contains_user_words() -> None:
    story = generate_ambitions("Northstar", "late buses", "RouteWise", "plan routes", "rain")
    assert "Northstar" in story
    assert "RouteWise" in story
    assert "late buses" in story


def test_blank_input_is_rejected() -> None:
    with pytest.raises(ValueError, match="Name is required"):
        generate_memorable_day("", "jazz", "Goa", "Sam", "tea", "chips")
