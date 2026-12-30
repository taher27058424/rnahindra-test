# Dummy Task Tracker

A simple Python project for testing a GitHub repository, commits, pull requests, and CI.

## Requirements
- Python 3.9+
- No external packages

## Run
```bash
python app.py
```

## Test
```bash
python -m unittest discover -s tests -v
```

## Upload to GitHub
```bash
git init
git add .
git commit -m "Initial dummy project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/dummy-task-tracker.git
git push -u origin main
```
Create an empty repository named `dummy-task-tracker` on GitHub first, and replace YOUR_USERNAME.
