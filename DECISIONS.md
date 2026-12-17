# Project Decisions

## Team

Team 03

## Individual repositories

- Student A — Matvei Dvoretskii — https://github.com/matveyklimov8-ux/geometry-game
- Student B — Mykhailo Pohrebniak — Mission 01 repository URL pending confirmation.
- Student C — Tymofii Paripa — Mission 01 repository URL pending confirmation.

## Selected base project

[Student A's Geometry Game repository](https://github.com/matveyklimov8-ux/geometry-game)

## Reasons for selecting the base project

The project already included the Point and Rectangle classes, geometry unit
tests, and a GitHub Actions workflow. This gave the team a tested starting point
for adding the Turtle interface.

## Solutions reused from other projects

The team carried forward the geometry classes, tests, and CI configuration from
the selected base project. No additional reuse from the other individual
projects is currently recorded.

## Development agreements

- Use feature branches.
- Review all pull requests.
- Run automated tests.
- Keep the main branch functional.
- Use `draw_grid(pen, size=20)` for the grid and `draw(self, pen)` for both
  graphical classes.
- Pass the existing Turtle pen to each drawing component. Manage the Turtle
  window in the user interface and keep `geometry.py` independent of Turtle.
