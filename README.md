# My Python Practice Exercises

A collection of Python exercises, interactive programs, and small personal projects that document my progress in learning programming and computer science.

I started this repository while studying Rice University's *Fundamentals of Computing* specialization on Coursera. Alongside the course, I experiment with new concepts, build my own applications, and explore tools used in software development.

My goal is to develop a strong foundation in programming before pursuing further studies in computer science, data science, and artificial intelligence.

## What I’m learning

- Python fundamentals, variables, data types, and mathematical operations
- Functions, Boolean logic, and conditional statements
- Loops, strings, lists, and dictionaries
- Input validation and exception handling
- Event-driven programming, graphical interfaces, and timers
- Debugging, code organisation, and version control with Git

## Repository structure

```text
My-Python-practice-exercises/
├── Python/
│   ├── Conditionals/
│   ├── Dictionaries/
│   ├── Event_driven_programs/
│   └── Functions/
├── .gitignore
└── README.md
```

The repository is organised by topic and will expand as I learn new concepts.

## Selected projects

| Project | Description |
| --- | --- |
| Simple Calculator | An interactive calculator with a graphical interface, arithmetic operations, and input validation. |
| Course Progress Tracker | Calculates study progress and the number of lessons per day needed to meet a completion goal. |
| Rock–Paper–Scissors–Lizard–Spock | A game that determines the winner using random choices and modular arithmetic. |
| Guess the Number | An interactive game that tracks guesses and provides feedback to the player. |
| Pig Latin Translator | A graphical application that transforms words into Pig Latin and validates user input. |
| Reaction Timer | An event-driven experiment working with timers and user interaction. |

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/HiMeCoolss/My-Python-practice-exercises.git
cd My-Python-practice-exercises
```

### 2. Set up a virtual environment

Python 3 is required. I currently develop using Python 3.13.

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows (PowerShell):

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, use the environment's Python executable directly:
`.\.venv\Scripts\python.exe` in place of `python` in the following commands.

### 3. Install dependencies

Most basic exercises use only the Python standard library. For interactive GUI programs that use the CodeSkulptor-compatible SimpleGUI library, install:

```bash
python -m pip install SimpleGUICS2Pygame
```

Individual scripts may require additional packages.

### 4. Run an exercise

In VS Code, select the interpreter inside `.venv` and open the desired Python file. Use **Run Python File in Terminal**, or run a script from the repository root:

```bash
python "Python/Event_driven_programs/Simple_calculator.py"
```

If a script has been renamed as the repository evolves, substitute its current path.

## Development tools

| Tool | Purpose |
| --- | --- |
| Python 3 | Main programming language |
| Visual Studio Code | Coding and debugging |
| Git and GitHub | Version control and progress tracking |
| SimpleGUICS2Pygame | Graphical, event-driven programs |
| Ruff | Code formatting and linting |
| PyInstaller | Experimenting with standalone desktop applications |

## What's next?

- Finish the introductory Python programming courses.
- Develop a stronger understanding of data structures, classes, and object-oriented programming.
- Practise writing more structured, reusable, and well-tested code.
- Build independent projects that solve practical problems.
- Gradually explore algorithms, data science, and AI.

## Learning resources

- [Rice University – Fundamentals of Computing Specialization](https://www.coursera.org/specializations/computer-fundamentals)
- [30 Days of Python by Asabeneh](https://github.com/Asabeneh/30-Days-Of-Python)
- [Python Documentation](https://docs.python.org/3/)
- [CodeSkulptor Documentation](https://py2.codeskulptor.org/docs.html)
- [SimpleGUICS2Pygame Documentation](https://simpleguics2pygame.readthedocs.io/en/latest/)

---

This is an ongoing learning repository, not a finished software product. Some exercises are inspired by course material, while others are experiments of my own. I use Git to document improvements, revisit earlier solutions, and reflect on how my programming skills develop.
