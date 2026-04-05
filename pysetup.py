from pathlib import Path
import os

path = input('Project Name: ')
root = Path(path) 

print("\n" + "-"*50 + "\n")
print('0. Enter any Key for basic Environment')
print('1. No Testing Environment')
print('2. No Git Environment')
print('3. No Testing & Git Environment')
print("\n" + "-"*50 + "\n")

choice = input("Choice (Any Key/1/2/3): ")
no_testing: bool = False
no_git: bool = False
match choice:
    case "1":
        no_testing = True
        print("Selected Option for no Testing\n")
    case "2":
        no_git = True
        print("Selected Option for no Git\n")
    case "3":
        no_testing = True
        no_git = True
        print("Selected Option for no Testing and no Git\n")
    case _:
        print("Selected Option for Basic Environment\n")

# DIRS
src_dir = root / 'src'
tests_dir = root / 'tests'

# ROOT
main_file = root / 'main.py'
readme_file = root / 'README.md'
gitignore_file = root / '.gitignore'
pytest_file = root / 'pytest.ini'

# SRC
init_file = src_dir / '__init__.py'
constants_file = src_dir / 'constants.py'

# CREATE
print("Creating Directories and Files...")

src_dir.mkdir(parents=True, exist_ok=True)

if not no_testing:
    tests_dir.mkdir(parents=True, exist_ok=True)

init_file.touch(exist_ok=True)
constants_file.touch(exist_ok=True)

# WRITE
print("Writing in Files...")

if not main_file.exists():
    main_file.write_text("if __name__ == '__main__':\n    pass")

if not pytest_file.exists() and not no_testing:
    pytest_file.write_text('[pytest]\npythonpath = .')

if not readme_file.exists() and not no_git:
    readme_file.write_text(f'# {root.name}')
    
if not gitignore_file.exists() and not no_git:
    gitignore_content = """.vscode
.venv
.env
.pytest_cache
__pycache__
"""
    
    gitignore_file.write_text(gitignore_content)

# VENV
print("Setting up Virtual Environment...")
os.system(f"python3 -m venv {root}/.venv")

# GIT
if not no_git:
    print("Initializing Git...")
    os.system(f'cd {root} && git init && git add . && git commit -m "Initial Commit"')

# END
print("\n" + "-"*50 + "\n")
print(f"Successfully created: {root.name}")
print(f"Location: {root.resolve()}")
print("\n" + "-"*50 + "\n")