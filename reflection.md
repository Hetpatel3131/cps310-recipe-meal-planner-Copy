# CPS 310 Final Project — Checkpoint 1 Reflection

## 1. Feature Selection

**Which three features did you select? Why?**

- Recipe Management: Search by Ingredient
- Meal Planning: Assign Recipes to Specific Days
- Grocery / Calculations: Generate a Grocery List

I chose these features because they work well together. Users can search for recipes using ingredients, assign recipes to different days, and eventually generate a grocery list based on their meal plan. I also wanted to build on the existing starter project without making the application too complicated.

## 2. Current Progress

**Which two features have you meaningfully implemented so far?**

I completed Search by Ingredient and Assign Recipes to Specific Days.

Search by Ingredient allows users to enter an ingredient and find recipes that contain it. It also works with uppercase and lowercase letters.

The meal-planning feature allows users to assign an existing recipe to a day of the week and view their weekly meal plan. Users can also replace an assigned meal.

Both features have been added to the application's menu.

## 3. Most Difficult Feature

**Which feature has been the most difficult so far?**

The meal-planning feature was more challenging because I needed to work with days of the week, recipe names, and a dictionary to store the assigned meals. I also needed to make sure invalid days and recipe names would not change the meal plan.

## 4. GitHub Issues

**Which Issues did you create? How did they help?**

I created three GitHub Issues:

- #1 — Add Search by Ingredient
- #2 — Assign Recipes to Specific Days
- #3 — Generate a Grocery List

These Issues helped me divide the project into smaller tasks and keep track of what was completed and what still needed to be done.

## 5. Branch / Pull Request

**Identify one branch or pull request that represents your development process.**

The `feature/ingredient-search` branch and Pull Request #4 represent my development process.

This branch contains the ingredient-search function, the application menu update, and five new tests.

I used a separate branch so changes could be reviewed and tested before merging them into `main`.

I also used `feature/meal-planning` for the second feature, which was merged through Pull Request #5.

## 6. Meaningful Commit

**Identify one meaningful commit.**

One meaningful commit was `665bae7`, which added the `search_by_ingredient()` function to `recipe_utils.py`.

This commit was useful because it focused on one specific change. It also made it easier to review the ingredient-search functionality separately from the menu and testing changes.

## 7. Testing

**What new tests did you add, and what do they verify?**

I added five ingredient-search tests and seven meal-planning tests.

The ingredient-search tests check matching ingredients, uppercase input, no matches, empty searches, and multiple matching recipes.

The meal-planning tests check valid and invalid days, invalid recipe names, uppercase input, replacing an assigned meal, all seven weekdays, and displaying the weekly plan.

I ran `python3 -m pytest -v` on my Mac, and all 19 tests passed.

## 8. Bug or Mistake

**Describe a bug, mistake, or unexpected behavior.**

One possible problem I checked was entering an invalid day when assigning recipes. I wanted to make sure the program would not accept a day such as "Holiday."

I added validation in `assign_recipe_to_day()` and tested it using `test_assign_recipe_to_invalid_day()`.

The test passed and confirmed that an invalid day does not change the meal plan. This was a possible problem I tested for rather than a bug I discovered after writing the code.

## 9. Current Code Quality

**What would you improve before the checkpoint if you had more time?**

I would improve the recipe selection process. Currently, users need to type the recipe name when assigning a meal.

I would prefer to let users select a recipe using its number from the displayed list. This would make the program easier to use and reduce mistakes when typing recipe names.

## 10. Remaining Plan

**What work remains before the final submission?**

My next step is implementing the Generate a Grocery List feature.

After that, I plan to add more tests, create the Docker configuration, set up GitHub Actions, and check the application's security and documentation.

I will also review the completed features, make sure the final tests pass, and complete the final reflection before submitting the project.
