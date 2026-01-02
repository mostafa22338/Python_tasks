Python scripts playground

This small scaffold contains three example scripts to practice:

- file_parser.py: simple CSV/TSV parser functions
- api_client.py: example HTTP API call using requests
- cli_tool.py: a Click-based CLI that uses the other modules

Requirements

- Python 3.8+
- pip install -r requirements.txt

How to run

Create a virtual environment and install dependencies:

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run examples:

```
python -m python_scripts.file_parser tests/data/sample.csv
python -m python_scripts.api_client
python -m python_scripts.cli_tool greet --name Alice
```

Run tests (PowerShell):

```
# from the project root
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

GitHub

Initialize a repo and push to GitHub:

```
cd python-scripts
git init
git add .
git commit -m "Initial scaffold"
# create remote repo on GitHub using the website or gh cli, then:
git remote add origin <your-remote-url>
git push -u origin main
```