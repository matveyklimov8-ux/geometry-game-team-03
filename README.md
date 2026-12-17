# Geometry Game

An object-oriented geometry game developed in Python.

## Project description

The application allows users to work with geometric objects,
calculate distances and rectangle areas, and determine whether
a point is located inside a rectangle.

A graphical user interface will be added using Python Turtle.

## Technologies

- Python
- Turtle
- Git
- GitHub
- GitHub Actions
- unittest

## Project setup

Clone the repository:

    git clone https://github.com/matveyklimov8-ux/geometry-game-team-03.git

Open the project directory:

    cd geometry-game-team-03

Create a virtual environment:

    python3 -m venv .venv

Activate the virtual environment:

    source .venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt

## Run the application

    python main.py

## Run the tests

    python -m unittest discover -s tests -v

The additional test `test_area_crossing_both_axes` checks that the area
is calculated from the differences between the corner coordinates
when the rectangle crosses both axes.

## Project status

Under development.

## Author

Matvei Dvoretskii

## Development Team

| Name | GitHub username |
|------|-----------------|
| Matvei Dvoretskii (A) | `matveyklimov8-ux` |
| Mykhailo Pohrebniak (B) | Pending confirmation |
| Tymofii Paripa (C) | Pending confirmation |

## Development Workflow

1. Create a GitHub Issue.
2. Assign a developer.
3. Create a feature branch.
4. Implement the functionality.
5. Test the changes.
6. Create a Pull Request.
7. Perform Code Review.
8. Verify CI results.
9. Merge into main.
