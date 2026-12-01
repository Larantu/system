# Python Console OS

> [!NOTE]
> THIS PROJECT IS NOT FINISHED AND I DO NOT HAVE INTENT TO CONTINUE THIS. I built this project in middle school while teaching myself Python. Some parts of the code are messy, some design choices are questionable, and there are probably a few bugs lurking around. Despite that, this was my first attempt at creating a larger multi-file application, and I'm proud of how much I learned from it.

A console-based operating system simulator written in Python.

The goal of this project was to create a simple operating-system-like environment where users could log in, access applications, and interact with the system through a custom command-line interface.

While this project was created early in my programming journey, it taught me many important concepts that I still use today, including program structure, modular design, user interaction, and basic software architecture.

---

## Features

### 🔐 User Login System

- Multiple predefined users
- Password authentication
- Login attempt limits
- Temporary lockout system after failed login attempts

### 💻 Custom Console Interface

- Operating-system-inspired command line
- Application launcher
- Built-in command system
- Help menu
- Exit and navigation commands

### 📦 Built-in Applications

#### Google Search

Search Google directly from the console using the Python Google Search library.

#### Calculator

Supports:

- Addition
- Subtraction
- Multiplication
- Division

#### Number Guessing Game

A simple game where players guess a randomly generated number between 1 and 10.

#### Help Utility

Displays available commands and information about using the system.

### 🎮 Experimental Game Support

Includes an early Pygame/Pyglet project where I started experimenting with game development concepts.

### 📂 Application Management

- App installation concept
- User-specific application access
- Modular multi-file architecture

---

## Demo

### Login

```text
user: Vilho
password: ******

Opening console...
100%

Console/
```

### Google Search

```text
Console/ Google

Search: python programming

https://www.python.org/
...
```

### Calculator

```text
kerto, jako, plus, miinus:
plus

First number: 5
Second number: 3

Result: 8
```

### Guessing Game

```text
Guess 1-10:
7

You Win
Wins: 1
```

---

## Project Structure

```text
Python-Console-OS/
│
├── testaus.py          # Main entry point
├── login.py            # Login system
├── consoles.py         # Console environment
├── Google.py           # Google search application
├── laskin.py           # Calculator
├── Ques_game.py        # Number guessing game
├── help.py             # Help menu
├── Käyttäjät.py        # User definitions
├── jump_game.py        # Experimental game project
└── ...
```

---

## Technologies Used

- Python
- Pygame
- Pyglet
- Google Search Python Library
- Command Line Interface (CLI)
