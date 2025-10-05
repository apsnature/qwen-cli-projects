# 0001-init-project.prompt.md

## Task Description
Initialize a Python project called "hello-world-qwen" using uv with the following requirements:
1. Initialize with uv init hello-world-qwen
2. Update main.py at project root file with:
   - A colorful hello world function using rich library (for consistent styling)
   - Input to get user's name
   - Display personalized greeting using rich library
3. Add dependencies: rich
4. Create a tests folder with pytest tests
5. Add a README.md with project description
6. Create a .gitignore file for Python projects
7. Set up pre-commit hooks with black and flake8

## Execution Summary
All tasks were completed successfully:

1. **Project Initialization**: Created the project with `uv init hello-world-qwen`
2. **Main.py Update**: Implemented a colorful hello world function with the rich library, user input for name, and personalized greeting
3. **Dependencies**: Added rich as a dependency in pyproject.toml
4. **Testing**: Created a tests folder with pytest tests for the main function
5. **Documentation**: Created a comprehensive README.md file
6. **Git Ignore**: Created a comprehensive .gitignore file for Python projects
7. **Pre-commit**: Set up pre-commit hooks with black and flake8

## Key Files Created/Modified
- pyproject.toml: Updated with dependencies and dev dependencies
- src/main.py: Main application with rich styling and user input
- tests/test_main.py: Pytest tests for the main function
- README.md: Project description and usage instructions
- .gitignore: Comprehensive Python .gitignore file
- .pre-commit-config.yaml: Pre-commit hooks configuration
- .git/: Git repository with pre-commit hooks installed

## Technical Notes
- Had to restructure the project to use a src directory for proper packaging
- Tests had to use sys.path manipulation to import from the src directory
- Used rich library for colorful terminal output
- Application takes user input for personalized greeting
- All tests pass successfully
- Pre-commit hooks are installed and configured

## Commands Used
- `uv init hello-world-qwen`
- `uv sync --all-extras` to install dependencies
- `uv run pytest` to run tests
- `uv run pre-commit install` to install pre-commit hooks
