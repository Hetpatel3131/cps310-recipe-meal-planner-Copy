
# CPS 310 Final Project
## Recipe & Meal Planner

This is my CPS 310 final project. It is a Python
command-line application that helps users find recipes
and plan meals for different days of the week.

I started with the provided Recipe & Meal Planner
starter project and added new features.

## Current Features

The application can:

- Load recipes from a JSON file
- Display all available recipes
- Search recipes by name
- Filter recipes by category
- View recipe details and ingredients
- Search recipes by ingredient
- Assign recipes to specific days of the week
- Display a weekly meal plan

## Features Selected for the Final Project

1. Recipe Management: Search by Ingredient
2. Meal Planning: Assign Recipes to Specific Days
3. Grocery / Calculations: Generate a Grocery List

The first two features have been implemented.
The grocery list feature is planned for the final
submission.

## Project Files

- `app.py` - Main application and menu
- `recipe_utils.py` - Recipe and meal planning functions
- `recipes.json` - Sample recipe data
- `config.json` - Application settings
- `test_recipe_utils.py` - Automated tests
- `requirements.txt` - Python dependencies

## Setup

Python is required to run this project.

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

## How to Use

Run the application and select an option from the menu.

For ingredient searching, choose option 5 and enter
an ingredient such as chicken, rice, or tomato.

For meal planning, choose option 6, enter a weekday,
and provide the name of an existing recipe.

Choose option 7 to view the weekly meal plan.

The meal plan is stored while the application is
running. It is not saved after the program closes.

## Testing

The project uses pytest for automated testing.

### macOS

```bash
python3 -m pytest -v
```

### Windows

```powershell
python -m pytest -v
```

At Checkpoint 1, the project contains 19 tests.
All 19 tests passed locally on macOS.

Tests cover recipe searching, category filtering,
JSON loading, ingredient searching, and meal planning.

## Development Workflow

I used GitHub Issues to organize the selected features.

Each completed feature was developed on a separate
branch, tested, and merged into the main branch
through a pull request.

Completed pull requests:

- PR #4: Add Search by Ingredient feature
- PR #5: Add Meal Planning Feature

## Remaining Work

Before the final submission, I plan to:

- Implement Generate a Grocery List
- Add automated tests for the grocery list
- Set up Docker
- Configure GitHub Actions for automated testing
- Review security and privacy considerations
- Complete the final documentation and reflection
```
