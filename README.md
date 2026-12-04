# Mad Libs Game

A small interactive Mad Libs game built with Python and Gradio. It includes
two templates: A Memorable Day and Ambitions.

## Run locally

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python app.py

Open the local Gradio URL printed in the terminal.

Run the tests with:

    python -m pytest

## Project structure

- app.py builds the Gradio interface.
- stories.py contains testable story-generation functions.
- tests/ contains input-validation and output tests.

This is a beginner-friendly project focused on functions, user input, and a
small web interface. It does not use external story text or generated assets.
