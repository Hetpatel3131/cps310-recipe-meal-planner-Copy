# CPS 310 Final Project — Final Reflection

## 1. Project Summary

**Which three features did you choose? What does each feature do in your final project?**

For my CPS 310 final project, I picked three features: Search by Ingredient, Assign Recipes to Specific Days, and Generate a Grocery List.

Search by Ingredient lets users type in an ingredient to find matching recipes. It ignores uppercase/lowercase differences and works with partial words too.

Assign Recipes to Specific Days lets users map saved recipes to any day of the week (Monday through Sunday), swap out a meal that is already planned, and view the full weekly schedule.

Generate a Grocery List pulls all the ingredients needed for the recipes assigned to that week and prints out each ingredient's name, quantity, and unit. I chose these three because they connect together naturally and make the base Recipe & Meal Planner actually useful for planning a week of meals.

## 2. Feature Challenge

**Which feature was the most difficult to implement? What specifically made it challenging?**

Assign Recipes to Specific Days was the hardest part to build because I had to keep track of different recipes across seven days without breaking existing assignments.

I ended up using a dictionary to store the day-to-recipe mapping and added input checks so invalid day names or non-existent recipes get rejected right away. I also had to be careful that overwriting one day's meal didn't mess up the rest of the week. Testing edge cases by hand and with pytest helped me catch where invalid inputs could slip through.

## 3. Git Workflow

**Identify one branch and one pull request that best represent your development process. What work happened there, and why did you separate that work from main?**

The `feature/meal-planning` branch and Pull Request #5 are the best examples of how I organized my work.

On that branch, I wrote the functions for assigning meals to weekdays and displaying the weekly plan, updated the main menu options, and added seven unit tests. Keeping it off `main` meant I could test everything and fix small bugs without breaking the working version of the app. Once all the tests passed, I merged it through PR #5.

## 4. Commit Quality

**Identify one commit from your history that you think is especially good. What makes it a useful commit?**

Commit `665bae7` is a good example because it only adds the `search_by_ingredient()` function in `recipe_utils.py`.

Instead of bundling a bunch of unrelated edits into one giant commit, it focuses on a single task. That makes the commit history much easier to read if someone wants to see exactly when and how ingredient search was added.

## 5. Testing Confidence

**Which test gives you the most confidence in your project? Why?**

The test that gives me the most confidence is `test_generate_grocery_list_multiple_days()`.

Since the grocery list depends on the meal planner working properly first, this test verifies two features at once by checking that ingredients are pulled accurately across multiple days. Along with that, I wrote tests for empty meal plans, missing recipes, repeated meals, and making sure generating a grocery list doesn't alter the original recipe list. Overall, all 27 tests in my suite pass locally.

## 6. Testing Curveball

**Your entire test suite passes, but a user reports that one of your features is broken. How could both things be true?**

A passing test suite only proves that the specific cases I wrote tests for work—it doesn't cover every possible way someone might use the app. A user could enter unexpected characters, combine menu actions in an order I didn't anticipate, or run into a file-path issue on their system.

If that happened, I would first reproduce the bug myself, find what caused it, write a new test that fails because of that bug, fix the code, and rerun the whole suite to make sure I didn't break anything else.

## 7. Regression

**Describe one bug, mistake, or unintended behavior that your tests caught during development. What test exposed it?**

While working on the meal planner, I wanted to be sure bad day inputs couldn't accidentally get saved into the weekly schedule dictionary.

I wrote `test_assign_recipe_to_invalid_day()` to pass a fake day like `"Holiday"` and verify that the function returns `False` without modifying the meal plan. Even though my validation handled it properly, keeping that test in the suite ensures that any future changes to the input logic won't silently introduce a bug later on.

## 8. Docker

**What problem does your Docker setup solve that requirements.txt alone does not?**

`requirements.txt` only installs the Python packages the app needs—it doesn't control which Python version someone has installed, what OS they are on, or how the program gets launched.

Docker packages the Python 3.12 runtime, working directory, dependencies, and startup command together into one image. That way, anyone can run the app the exact same way without fighting local setup differences. I built the image and tested the container directly on my Mac to confirm it worked.

## 9. Docker Curveball

**Your project works correctly on your computer but fails inside Docker. What are two things you would investigate first, and why?**

First, I would check the `Dockerfile` to make sure every required file—especially `config.json` and `recipes.json`—actually got copied into the container image and isn't being blocked by `.dockerignore`.

Second, I would check the container logs and compare the Python version and installed packages inside Docker against my local setup, since a missing dependency or path mismatch is usually why something runs locally but crashes in a container.

## 10. Continuous Integration

**Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.**

Whenever I push a commit to `main`, GitHub Actions triggers my Python Tests workflow automatically. It spins up an Ubuntu runner, checks out my repository code, sets up Python 3.12, installs the packages from `requirements.txt`, and runs `pytest`.

If every test passes, the commit gets a green checkmark; if anything fails, the workflow stops and shows the error output in the Actions log. My workflow ran cleanly and passed.

## 11. CI Curveball

**What does a green CI result prove about your project? What does it not prove?**

A green CI checkmark proves that my code installs cleanly and passes all automated tests on a fresh Ubuntu environment.

What it doesn't prove is that the app is 100% bug-free, handles every weird user input, or has no security flaws—it only tests what I explicitly wrote assertions for. Manual testing and reviewing edge cases are still necessary alongside CI.

## 12. AI-Assisted Development

**Describe one AI suggestion you accepted or adapted during the project. How did you verify that the suggestion was appropriate?**

I built the core ingredient-search, meal-planning, and grocery-list features myself, and used ChatGPT as a debugging and reference helper when I got stuck on edge cases or test structure.

For example, when I was double-checking how my meal-planning function handled bad inputs, I asked ChatGPT for feedback on tightening the validation so invalid days or missing recipe names return `False` without changing the existing meal dictionary. I adapted that check into my code, wrote `test_assign_recipe_to_invalid_day()` and `test_assign_recipe_to_invalid_recipe()` to test it, and confirmed all 27 tests passed both locally and in Docker.

## 13. AI Judgment

**Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification. Why?**

When I asked about edge cases for the grocery list, ChatGPT suggested automatically merging duplicate ingredients and adding their amounts together across different meals.

I decided not to use that idea because different recipes list the same ingredient with different units (like grams in one recipe and cups or tablespoons in another). Simply adding the numbers together without unit conversion logic would create wrong quantities. Keeping each recipe's ingredients listed separately was safer, avoided unit-mismatch bugs, and stayed focused on the actual feature requirements.

## 14. Security & Privacy

**Identify one security or privacy risk you checked for in your project. What did you do to reduce that risk?**

I checked the repo to make sure I wasn't accidentally pushing sensitive data, local environment folders, or cache files to GitHub.

I verified that `config.json` only holds basic app settings (the title, recipe file path, and default servings), and made sure `.gitignore` excludes `.env` files, virtual environments, and `__pycache__`. I also turned on GitHub's Dependency Graph and Dependabot Alerts so I'd get notified if any package in `requirements.txt` had a known security issue.

## 15. Professional Handoff

**Imagine another developer clones your repository tomorrow and you are unavailable to help them. What parts of your repository would help them understand, run, test, and continue the project?**

They could start with `README.md` to see what the app does and how to install and run it, then use `requirements.txt` or the `Dockerfile` (along with `.dockerignore`) to get the environment running quickly.

To understand the codebase and avoid breaking things, they could run the tests in `test_recipe_utils.py` and look through the GitHub Issues, branches, and PR history to see how each feature was built and merged.

## 16. Final Self-Assessment

**What part of the project are you most proud of? If you had one additional week, what would you improve first and why?**

I'm most proud of getting all three features working together smoothly in one CLI app while also using Git branches, pull requests, pytest, Docker, and GitHub Actions in a real workflow.

If I had one more week, I would change the meal-planning menu so users can pick recipes by number instead of typing out the full recipe name every time, since typing full names makes typos too easy.
