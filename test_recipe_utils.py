
"""Tests for the Recipe & Meal Planner."""

import json


from recipe_utils import (
    DAYS_OF_WEEK,
    assign_recipe_to_day,
    display_meal_plan,
    filter_by_category,
    load_config,
    load_recipes,
    search_by_name,
    search_by_ingredient,
)


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample


# Tests for Search by Ingredient


def test_search_by_ingredient_finds_match():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "tomato"}]},
        {"name": "Rice", "ingredients": [{"name": "rice"}]},
    ]

    result = search_by_ingredient(recipes, "tomato")

    assert len(result) == 1
    assert result[0]["name"] == "Pasta"


def test_search_by_ingredient_ignores_case():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "Tomato"}]},
    ]

    result = search_by_ingredient(recipes, "TOMATO")

    assert len(result) == 1


def test_search_by_ingredient_no_match():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "tomato"}]},
    ]

    result = search_by_ingredient(recipes, "chicken")

    assert result == []


def test_search_by_ingredient_empty_input():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "tomato"}]},
    ]

    result = search_by_ingredient(recipes, "")

    assert result == []


def test_search_by_ingredient_multiple_matches():
    recipes = [
        {"name": "Pasta", "ingredients": [{"name": "tomato"}]},
        {"name": "Soup", "ingredients": [{"name": "tomato"}]},
        {"name": "Rice", "ingredients": [{"name": "rice"}]},
    ]

    result = search_by_ingredient(recipes, "tomato")

    assert len(result) == 2
    assert result[0]["name"] == "Pasta"
    assert result[1]["name"] == "Soup"



# Tests for Meal Planning


def test_assign_recipe_to_monday():
    recipes = [{"name": "Tomato Basil Pasta"}]
    meal_plan = {}

    result = assign_recipe_to_day(
        meal_plan, "Monday", "Tomato Basil Pasta", recipes
    )

    assert result is True
    assert meal_plan["Monday"] == "Tomato Basil Pasta"


def test_assign_recipe_to_invalid_day():
    recipes = [{"name": "Tomato Basil Pasta"}]
    meal_plan = {}

    result = assign_recipe_to_day(
        meal_plan, "Holiday", "Tomato Basil Pasta", recipes
    )

    assert result is False
    assert meal_plan == {}


def test_assign_recipe_to_invalid_recipe():
    recipes = [{"name": "Tomato Basil Pasta"}]
    meal_plan = {}

    result = assign_recipe_to_day(
        meal_plan, "Tuesday", "Pizza", recipes
    )

    assert result is False
    assert meal_plan == {}


def test_assign_recipe_ignores_uppercase():
    recipes = [{"name": "Tomato Basil Pasta"}]
    meal_plan = {}

    result = assign_recipe_to_day(
        meal_plan, "MONDAY", "TOMATO BASIL PASTA", recipes
    )

    assert result is True
    assert meal_plan["Monday"] == "Tomato Basil Pasta"


def test_assign_recipe_replaces_existing_meal():
    recipes = [
        {"name": "Tomato Basil Pasta"},
        {"name": "Berry Smoothie"},
    ]
    meal_plan = {"Monday": "Tomato Basil Pasta"}

    result = assign_recipe_to_day(
        meal_plan, "Monday", "Berry Smoothie", recipes
    )

    assert result is True
    assert meal_plan["Monday"] == "Berry Smoothie"


def test_meal_plan_supports_all_seven_days():
    assert len(DAYS_OF_WEEK) == 7
    assert DAYS_OF_WEEK[0] == "Monday"
    assert DAYS_OF_WEEK[-1] == "Sunday"


def test_display_meal_plan(capsys):
    meal_plan = {"Monday": "Tomato Basil Pasta"}

    display_meal_plan(meal_plan)

    output = capsys.readouterr().out

    assert "Monday: Tomato Basil Pasta" in output
    assert "Tuesday: No meal assigned" in output
    assert "Sunday: No meal assigned" in output

