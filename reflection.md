# CPS 310 Final Project — Final Reflection

## 1. Project Summary

**Which three features did you choose? What does each feature do in your final project?**

For my CPS 310 final project, I selected Search by Ingredient, Assign Recipes to Specific Days, and Generate a Grocery List.

Search by Ingredient allows users to find recipes based on ingredients they enter. The search is case-insensitive and supports partial matches.

Assign Recipes to Specific Days allows users to assign existing recipes to any day from Monday through Sunday. Users can also replace an assigned meal and view their weekly meal plan.

Generate a Grocery List collects ingredients from the recipes assigned to the weekly meal plan. It displays ingredient names, quantities, and measurement units.

I chose these features because they work together to make the original Recipe & Meal Planner more useful.

## 2. Feature Challenge

**Which feature was the most difficult to implement? What specifically made it challenging?**

The meal-planning feature was the most challenging because it required managing recipes assigned to different days of the week.

I used a dictionary to store meal assignments and added validation to prevent invalid days and recipe names. I also had to make sure replacing one day's recipe did not affect other assignments.

Testing different inputs helped me understand how to handle these situations.

## 3. Git Workflow

**Identify one branch and one pull request that best represent your development process. What work happened there, and why did you separate that work from main?**

The `feature/meal-planning` branch and Pull Request #5 represent my development workflow.

On this branch, I added functions for assigning recipes to weekdays and displaying the weekly meal plan. I also updated the application's menu and added seven automated tests.

I kept this work separate from `main` so I could review and test it before merging. After the tests passed, the changes were merged through Pull Request #5.

This helped keep the main branch stable during development.

## 4. Commit Quality

**Identify one commit from your history that you think is especially good. What makes it a useful commit?**

One meaningful commit was `665bae7`, which added the `search_by_ingredient()` function to `recipe_utils.py`.

I consider this a useful commit because it focuses on one specific change rather than combining several unrelated changes.

It makes the development history easier to understand and allows someone reviewing the repository to identify when the ingredient-search functionality was added.

## 5. Testing Confidence

**Which test gives you the most confidence in your project? Why?**

One important test is `test_generate_grocery_list_multiple_days()`.

This test checks whether the grocery-list generator correctly collects ingredients from recipes assigned to different days.

It gives me confidence because grocery-list generation depends on the meal-planning feature working correctly.

I also tested empty meal plans, missing recipes, repeated meals, and whether generating a grocery list changes the original recipe data.

The final test suite contains 27 tests, which passed locally.

## 6. Testing Curveball

**Your entire test suite passes, but a user reports that one of your features is broken. How could both things be true?**

Passing tests means the application works for the situations covered by those tests. It does not guarantee that every possible user interaction will work.

For example, the tests might not cover unexpected input formats or certain combinations of user actions.

If a user reported a problem, I would try to reproduce it, identify the cause, write a new test for the situation, and fix the code.

I would then rerun the entire test suite to check for regressions.

## 7. Regression

**Describe one bug, mistake, or unintended behavior that your tests caught during development. What test exposed it?**

One important behavior I checked was whether invalid weekdays could change the meal plan.

The `test_assign_recipe_to_invalid_day()` test verifies that entering a value such as "Holiday" returns `False` and leaves the meal plan unchanged.

This test passed and confirmed that the validation worked correctly.

Although this was not a regression I discovered after implementation, the test helps prevent a future code change from accidentally allowing invalid weekdays.

## 8. Docker

**What problem does your Docker setup solve that requirements.txt alone does not?**

The `requirements.txt` file specifies the Python dependencies needed by the project.

Docker provides a more complete and consistent environment by defining the Python version, working directory, installed dependencies, and application startup command.

This makes it easier to run the application on another computer without manually recreating the same setup.

I successfully built the Docker image and ran the Recipe & Meal Planner inside a container on my Mac.

## 9. Docker Curveball

**Your project works correctly on your computer but fails inside Docker. What are two things you would investigate first, and why?**

First, I would check the Dockerfile to confirm that all required application files, including `config.json` and `recipes.json`, were copied into the container.

Second, I would check the Python version and installed dependencies inside Docker because they might differ from my local environment.

I would also read the container's error messages to identify where the failure occurred.

## 10. Continuous Integration

**Explain what happens from the moment you push a commit to GitHub until your GitHub Actions workflow finishes.**

When I push a commit to the `main` branch, GitHub Actions automatically starts the Python Tests workflow.

The workflow runs on a GitHub-hosted Ubuntu runner, checks out the repository, and installs Python 3.12.

It then installs the project dependencies from `requirements.txt` and runs the pytest test suite.

If the commands complete successfully, GitHub displays a green checkmark. If a command fails, GitHub reports the failure in the workflow logs.

My GitHub Actions workflow completed successfully.

## 11. CI Curveball

**What does a green CI result prove about your project? What does it not prove?**

A green CI result confirms that the configured workflow completed successfully in the environment used by GitHub Actions.

For my project, this means the automated tests ran without failures.

However, it does not prove that the application is completely free of bugs, secure against every possible problem, or working correctly on every operating system.

That is why manual testing, Docker verification, and code review are still important.

## 12. AI-Assisted Development

**Describe one AI suggestion you accepted or adapted during the project. How did you verify that the suggestion was appropriate?**

I used ChatGPT to help develop the ingredient-search, meal-planning, and grocery-list functions and their tests.

One suggestion I accepted was using input validation in the meal-planning feature so invalid days and recipe names would not change the meal plan.

I reviewed the function's behavior and verified it using pytest tests, including `test_assign_recipe_to_invalid_day()` and `test_assign_recipe_to_invalid_recipe()`.

I also ran the final test suite locally and verified the application could start inside Docker.

## 13. AI Judgment

**Describe one AI suggestion that you rejected, changed significantly, or would not trust without further verification. Why?**

One approach I would not trust without further testing is automatically combining duplicate grocery ingredients.

Different recipes can use the same ingredient with different measurement units. Combining quantities without checking units could produce an incorrect grocery list.

For this project, I kept the ingredients as separate entries because my selected feature was Generate a Grocery List, not Combine Duplicate Grocery Ingredients.

Before implementing automatic quantity combining, I would need additional validation, unit-handling rules, and tests.

This demonstrates why I would not automatically accept every suggested improvement without checking whether it fits the project requirements.

## 14. Security & Privacy

**Identify one security or privacy risk you checked for in your project. What did you do to reduce that risk?**

One security concern I reviewed was accidentally exposing sensitive information through configuration files or unnecessary files committed to GitHub.

I checked `config.json` and confirmed that it contains only the application title, recipe filename, and default serving count.

I also reviewed `.gitignore`, which excludes environment files, virtual environments, and Python cache files.

I enabled GitHub's Dependency Graph and Dependabot Alerts to help identify known vulnerabilities in project dependencies.

These checks reduce some risks, although they do not guarantee that every security issue has been found.

## 15. Professional Handoff

**Imagine another developer clones your repository tomorrow and you are unavailable to help them. What parts of your repository would help them understand, run, test, and continue the project?**

The README explains the application's purpose, implemented features, installation steps, and instructions for running the application.

The `requirements.txt` file lists the required Python packages.

The `Dockerfile` and `.dockerignore` help another developer build and run the application in a container.

The `test_recipe_utils.py` file contains automated tests that help verify existing functionality.

The GitHub Issues, branches, commits, and pull requests also provide a history of the development process and show how the features were added.

These resources would help another developer understand and maintain the project.

## 16. Final Self-Assessment

**What part of the project are you most proud of? If you had one additional week, what would you improve first and why?**

I am most satisfied with connecting the three features into one application.

The program allows users to search for recipes, assign meals to specific days, and generate grocery lists based on those selections.

I also gained experience using GitHub branches, pull requests, pytest, Docker, and continuous integration together.

If I had one additional week, I would improve the meal-planning interface by allowing users to select recipes using numbers instead of typing full recipe names.

This would make the application easier to use and reduce input errors.
