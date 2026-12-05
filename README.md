
# CPS 310 Final Project
## Recipe & Meal Planner

Recipe & Meal Planner is a Python command-line application
that helps users explore recipes, plan meals for the week,
and generate grocery lists.

The project began with the CPS 310 starter application
and was extended with three major features.

## Features

### Original Features
- Load recipes from a JSON file
- List available recipes
- Search recipes by name
- Filter recipes by category
- View recipe details
- Load settings from config.json

### Final Project Features

**1. Search by Ingredient**

Users can search for recipes containing a specific
ingredient. Searches ignore uppercase and lowercase
differences.

**2. Assign Recipes to Specific Days**

Users can assign existing recipes to Monday through
Sunday and display the weekly meal plan.

An existing day's assignment can be replaced.

**3. Generate a Grocery List**

Users can generate a grocery list based on recipes
assigned to the weekly meal plan.

The list includes ingredient names, quantities,
and measurement units.

Ingredients are listed separately for each meal.
Duplicate ingredient quantities are not combined.

## Application Menu

1. List all recipes
2. Search recipes by name
3. Filter recipes by category
4. View recipe details
5. Search recipes by ingredient
6. Assign recipe to a day
7. View weekly meal plan
8. Generate grocery list
9. Exit

## Project Files

- `app.py` - Main application and menu
- `recipe_utils.py` - Recipe, meal planning, and grocery functions
- `recipes.json` - Sample recipe collection
- `config.json` - Application configuration
- `test_recipe_utils.py` - Automated pytest tests
- `requirements.txt` - Python dependencies
- `Dockerfile` - Docker image configuration
- `.dockerignore` - Excluded Docker build files
- `.gitignore` - Excluded Git files
- `.github/workflows/tests.yml` - GitHub Actions CI workflow
- `reflection.md` - Project reflection

## Requirements

- Python 3.12 or compatible version
- pip
- Docker Desktop (optional for local Python use)
- Git (for development)

## Installation

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

### Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the Application

### macOS

```bash
python3 app.py
```

### Windows

```powershell
python app.py
```

## How to Use

Select an option from the displayed application menu.

To search by ingredient, choose option 5 and enter
an ingredient such as chicken or tomato.

To assign a recipe, choose option 6, enter a weekday
and provide an existing recipe name.

Choose option 7 to view the weekly meal plan.

Choose option 8 to generate the grocery list based
on the selected meals.

The current meal plan is stored in memory and is
not preserved after the application closes.

## Automated Testing

The application uses pytest.

Run the complete test suite:

### macOS

```bash
python3 -m pytest -v
```

### Windows

```powershell
python -m pytest -v
```

The final project contains 27 automated tests.

The tests cover:

- Recipe name searching
- Category filtering
- JSON data loading
- Ingredient searching
- Valid and invalid meal assignments
- Case-insensitive input
- Replacing assigned meals
- Weekly meal plan display
- Grocery list generation
- Empty meal plans
- Missing recipes
- Multiple planned meals
- Repeated recipes
- Preservation of original recipe data

## Docker

Docker provides a reproducible environment for
running the application.

### Build the Image

Open a terminal in the project directory:

```bash
docker build -t recipe-meal-planner .
```

### Run the Container

```bash
docker run --rm -it recipe-meal-planner
```

The `-it` flags allow interaction with the
application's command-line menu.

The `--rm` flag removes the stopped container.

## Continuous Integration

The repository uses GitHub Actions to run tests
automatically.

Workflow file:

`.github/workflows/tests.yml`

The workflow runs when:

- Code is pushed to `main`
- A pull request targets `main`

GitHub Actions sets up Python, installs dependencies,
and runs the pytest suite.

## GitHub Development Workflow

The project uses GitHub Issues, branches, commits,
and pull requests.

The three feature branches were:

- `feature/ingredient-search`
- `feature/meal-planning`
- `feature/grocery-list`

Completed pull requests:

- PR #4 - Search by Ingredient
- PR #5 - Meal Planning
- PR #6 - Generate a Grocery List

Each major feature was developed and tested
separately before being merged into `main`.

## Security and Privacy

The application uses local JSON files and
does not require user accounts or API keys.

The `.gitignore` and `.dockerignore` files
exclude unnecessary local development files
from version control and Docker builds.

The project does not intentionally collect
or transmit personal information.

## Limitations

- Weekly meal plans are not saved after exiting.
- Recipe selection requires typing an existing name.
- Grocery ingredients are listed individually.
- Grocery list quantities are not combined.
- The application runs through a command-line interface.
