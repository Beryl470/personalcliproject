# Project Management CLI Tool

## Features
- Add users
- Add projects
- Add tasks
- JSON persistence
- CLI via argparse
- Pretty terminal output using Rich

## Installation
pip install -r requirements.txt

## Usage
python main.py add-user --name "Alex"
python main.py add-project --user "Alex" --title "CLI Tool"
python main.py add-task --project "CLI Tool" --title "Implement feature"