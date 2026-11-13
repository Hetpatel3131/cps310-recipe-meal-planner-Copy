
"""Utility functions for the Recipe & Meal Planner."""

import json


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if recipe["category"].lower() == category
    ]


def search_by_ingredient(recipes, search_term):
    """Find recipes containing a specific ingredient."""
    search_term = search_term.strip().lower()

    if not search_term:
        return []

    matches = []

    for recipe in recipes:
        for ingredient in recipe["ingredients"]:
            if search_term in ingredient["name"].lower():
                matches.append(recipe)
                break

    return matches


# Meal Planning Feature

DAYS_OF_WEEK = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]


def assign_recipe_to_day(meal_plan, day, recipe_name, recipes):
    """Assign an existing recipe to a day of the week."""
    day = day.strip().capitalize()
    recipe_name = recipe_name.strip()

    if day not in DAYS_OF_WEEK:
        return False

    for recipe in recipes:
        if recipe["name"].lower() == recipe_name.lower():
            meal_plan[day] = recipe["name"]
            return True

    return False


def display_meal_plan(meal_plan):
    """Display the recipes assigned to each day."""
    print("\nWeekly Meal Plan")
    print("----------------")

    for day in DAYS_OF_WEEK:
        recipe = meal_plan.get(day, "No meal assigned")
        print(f"{day}: {recipe}")
