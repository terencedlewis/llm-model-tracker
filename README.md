# LLM Model Tracker

A simple command-line app to store and manage Large Language Models (LLMs) using a local SQLite database. Built for developers and AI enthusiasts who want a lightweight way to track which models they use and who provides them.

---

## Epic

**As an AI practitioner**, I want a simple local tool to keep track of LLM models and their providers, so I can quickly reference and manage the models I work with without relying on external services or spreadsheets.

---

## Features

- Add a model with a name and provider
- List all stored models in a formatted table
- Persistent local storage via SQLite (`models.db`)
- Lightweight — no external dependencies, pure Python stdlib

---

## User Story

> **As a developer**, I want to add LLM models by name and provider from the command line, so that I can maintain a personal reference of models I use across projects.

**Acceptance Criteria:**
- I can run the app and enter `add` to store a new model
- I can enter `list` to see all saved models displayed in a table
- Data persists between sessions (SQLite file retained on disk)
- I can type `exit` to quit the app cleanly

---

## How to Use

### Prerequisites
- Python 3.x installed

### Run the app

```bash
python3 tracker.py
```

### Commands

| Command | Description                        |
|---------|------------------------------------|
| `add`   | Add a new model (prompts for name and provider) |
| `list`  | Display all stored models          |
| `exit`  | Quit the application               |

### Example Session

```
Enter command (add/list/exit): add
Model name: GPT-4o
Provider: OpenAI
Model 'GPT-4o' by 'OpenAI' added successfully.

Enter command (add/list/exit): list

ID    Name                           Provider            
-------------------------------------------------------
1     GPT-4o                         OpenAI              
2     Claude 3.5                     Anthropic           

Enter command (add/list/exit): exit
Goodbye!
```

---

## Project Structure

```
llm-model-tracker/
├── tracker.py   # Main application
├── models.db    # SQLite database (auto-created, git-ignored)
└── .gitignore
```
