"""Story templates for the Mad Libs application."""

from __future__ import annotations


def _required(value: str, label: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{label} is required.")
    return cleaned


def generate_memorable_day(
    name: str,
    song: str,
    location: str,
    friend: str,
    drink: str,
    snack: str,
) -> str:
    """Create the memorable-day story from six user-provided words."""

    name = _required(name, "Name")
    song = _required(song, "Song")
    location = _required(location, "Location")
    friend = _required(friend, "Friend name")
    drink = _required(drink, "Drink")
    snack = _required(snack, "Snack")
    return (
        f"One day, {name} and {friend} decided to sing a {song} song in "
        f"{location}. They drank {drink}, ate {snack}, and laughed until sunset. "
        "It became a memorable day they would happily repeat."
    )


def generate_ambitions(
    company: str,
    problem: str,
    app_name: str,
    activity: str,
    challenge: str,
) -> str:
    """Create the startup-themed story from five user-provided words."""

    company = _required(company, "Company")
    problem = _required(problem, "Problem")
    app_name = _required(app_name, "App")
    activity = _required(activity, "Activity")
    challenge = _required(challenge, "Challenge")
    return (
        f"{company} is building {app_name}, an app that helps people solve "
        f"{problem} while they {activity}. The team learned to handle {challenge}, "
        "test small ideas, and improve the product one release at a time."
    )
