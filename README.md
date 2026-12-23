<p align="center">
  <img src="screenshots/login.png" alt="Guess Master - Number Guessing Game" width="100%">
</p>

<h1 align="center">
GUESS MASTER – NUMBER GUESSING GAME
</h1>

<p align="center">
  An Interactive Python-Based Number Guessing Game with SQLite Database Integration
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white) ![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange) ![SQLite](https://img.shields.io/badge/Database-SQLite-blue?logo=sqlite&logoColor=white) ![Random](https://img.shields.io/badge/Module-Random-green) ![Status](https://img.shields.io/badge/Status-Active-success)

</p>

---

## 📚 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Game Modes](#game-modes)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Working Principle](#working-principle)
- [Scoring System](#scoring-system)
- [Database Design](#database-design)
- [Screenshots](#screenshots)
- [Performance Highlights](#performance-highlights)
- [Roadmap](#roadmap)
- [Future Scope](#future-scope)
- [Project Structure](#project-structure)

---

<div id="overview">

## 📖 Overview

The **Guess Master – Number Guessing Game** is an interactive desktop application developed using Python and Tkinter that challenges players to identify a randomly generated secret number within a limited number of attempts.

The application provides three difficulty levels: Easy, Medium, and Hard. Players enter their names, select a difficulty level, and receive hints indicating whether their guesses are too high or too low.

Built using **Python, Tkinter, SQLite, and Random**, the application combines an interactive graphical user interface with database-driven score management.

The system stores player information, game configurations, and scores in a structured SQLite database, allowing players to view historical scores through a leaderboard.

</div>

---

<div id="features">

## ✨ Features

- 🎮 Interactive Number Guessing Game
- 🖥️ User-Friendly Tkinter Graphical Interface
- 🎯 Three Difficulty Levels
- 🔢 Random Number Generation
- 💡 Real-Time Guess Feedback
- ⏳ Limited Attempts Based on Difficulty
- 🏆 Dynamic Score Calculation
- 👤 Player Name Registration
- 🗄️ SQLite Database Integration
- 📊 High Score Leaderboard
- 🔄 Replay and Difficulty Selection
- ⚡ Lightweight Desktop Application
- 💾 Persistent Score Storage

</div>

---

<div id="technology-stack">

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.x | Core Programming Language |
| Tkinter | Graphical User Interface |
| SQLite3 | Database Management |
| Random | Random Number Generation |
| SQL | Database Queries and Operations |
| Object-Oriented Programming | Application Structure |
| Messagebox | Game Notifications and Alerts |

</div>

---

<div id="game-modes">

## 🎮 Game Modes

The application provides three difficulty levels with different number ranges and attempt limits.

| Difficulty | Number Range | Maximum Attempts |
|------------|--------------|------------------|
| 🟢 Easy | 1 – 50 | 10 |
| 🟠 Medium | 1 – 100 | 7 |
| 🔴 Hard | 1 – 200 | 5 |

Players can select their preferred difficulty before starting each round.

</div>

---

<div id="system-architecture">

## ⚙️ System Architecture

```mermaid
flowchart TD

A[Application Launch] --> B[Tkinter GUI]

B --> C[Player Name Entry]

C --> D[Difficulty Selection]

D --> E[Game Configuration]

E --> F[Random Number Generation]

F --> G[Player Guess Input]

G --> H[Guess Validation]

H --> I{Compare Guess}

I -->|Too Low| J[Display Too Low]
I -->|Too High| K[Display Too High]
I -->|Correct| L[Calculate Score]

J --> M[Check Attempts]
K --> M

M -->|Attempts Remaining| G
M -->|Limit Reached| N[Game Over]

L --> O[Save Score to SQLite]
N --> P[Play Again Option]

O --> P

P -->|Yes| D
P -->|No| Q[Return to Main Menu]

B --> R[View High Scores]
R --> S[Retrieve Scores from SQLite]
S --> T[Display Leaderboard]
```

</div>

---

<div id="installation">

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/USERNAME/Guess-Master-Number-Guessing-Game.git
```

### Move into Project Directory

```bash
cd Guess-Master-Number-Guessing-Game
```

### Install Dependencies

No external Python packages are required. The project uses built-in Python libraries:

tkinter
sqlite3
random
*Note* Tkinter must be available in your Python installation.

### Run the Application

```bash
python guess_master.py
```

---

<div id="working-principle">

## 🔄 Working Principle

The game follows an interactive process to generate random numbers, validate player guesses, and calculate scores.

### 1. Player Registration

Players enter their names through the starting screen. Player information is stored in the SQLite database.

### 2. Difficulty Selection

Players select Easy, Medium, or Hard mode. Each mode defines a specific number range and maximum number of attempts.

### 3. Random Number Generation

The Python Random module generates a secret number within the selected range.

### 4. Guess Validation

The application compares the entered number with the randomly generated target number.

| Condition | Feedback |
|-----------|----------|
| Guess < Target | Too Low! |
| Guess > Target | Too High! |
| Guess = Target | Correct Guess! |

### 5. Game Completion

The game ends when the player guesses the correct number or exhausts all available attempts.

### 6. Score Storage

When a player successfully guesses the number, the score is calculated and stored in the SQLite database.

</div>

---

<div id="scoring-system">

## 🏆 Scoring System

The application calculates scores based on the difficulty level and the number of attempts used.

### Score Calculation

```python
score = (max_attempts - attempts + 1) * 10
```

### Example Score


| Difficulty | Number Range | Maximum Attempts |
|------------|--------------|------------------|
| Easy | 1 | 100 |
| Easy | 5 | 60 |
| Medium | 1 | 70 |
| Medium | 4 | 40 |
| Hard | 1 | 50 |
| Hard | 5 | 10 |

Note: Players receive higher scores for guessing the correct number in fewer attempts. Unsuccessful rounds do not generate a score.

</div>

---

<div id="database-design">

## 🗄️ Database Design

The application uses SQLite to maintain player records, game configurations, and game scores.

### Database Tables

**1. Player**

Stores player information.

| Column | Description |
|--------|-------------|
| player_id | Primary Key |
| player_name | Player Name |

**2. GameMode**

Stores available difficulty configurations.

| Column | Description |
|--------|-------------|
| mode_id | Primary Key |
| mode_name | Difficulty Level |
| range_start | Minimum Number |
| range_end | Maximum Number |
| max_attempts | Attempt Limit |

**3. GameScore**

Stores the scores achieved by players.

| Column | Description |
|--------|-------------|
| score_id | Primary Key |
| player_id | Foreign Key |
| mode_id | Foreign Key |
| score | Player Score |

### Database Features

- Structured Relational Database Design
- Primary and Foreign Key Relationships
- Automatic Table Creation
- Predefined Difficulty Configurations
- Persistent Player Score Storage
- SQL JOIN Operations for Leaderboard Retrieval
- Scores Ordered from Highest to Lowest

The database file `game_database.db` is automatically created when the application runs for the first time.

</div>

---

<div id="screenshots">

## 📸 Screenshots

### Welcome Screen

![Welcome Screen](screenshots/login.png)

### Difficulty Selection

![Difficulty Selection](screenshots/levels.png)

### Gameplay Interface

![Gameplay Interface](screenshots/game-screen.png)

### High Score Leaderboard

![Leaderboard](screenshots/scoreboard.png)

</div>

---

<div id="performance-highlights">

## ⚡ Performance Highlights

- Fast Random Number Generation
- Responsive Graphical User Interface
- Lightweight SQLite Database
- Efficient Score Retrieval
- Real-Time Guess Validation
- Structured Object-Oriented Implementation
- Automatic Database Initialization
- Persistent Game Score Management
- Minimal External Dependencies

</div>

---

<div id="roadmap">

## 🛣️ Roadmap

### Current Features

- [x] Player Name Registration
- [x] Random Number Generation
- [x] Easy Difficulty Mode
- [x] Medium Difficulty Mode
- [x] Hard Difficulty Mode
- [x] Guess Validation and Feedback
- [x] Attempt-Based Score Calculation
- [x] SQLite Database Integration
- [x] High Score Leaderboard
- [x] Replay Functionality

### Upcoming Features

- [ ] Countdown Timer
- [ ] Player Profile Management
- [ ] Daily Challenge Mode
- [ ] Global Leaderboard
- [ ] Sound Effects and Animations
- [ ] Custom Number Range Selection
- [ ] Game Statistics and Progress Tracking
- [ ] Enhanced GUI Design

</div>

---

<div id="future-scope">

## 🚀 Future Scope

Guess Master can be further enhanced into a feature-rich gaming application through the integration of additional functionalities.

Potential enhancements include:

- Online Multiplayer Number Guessing
- Cloud-Based Score Management
- User Authentication
- Advanced Leaderboard System
- AI-Based Difficulty Adjustment
- Timed Challenge Mode
- Achievement and Reward System
- Game Statistics Dashboard
- Customizable Game Settings
- Improved User Interface and Animations

These enhancements can transform the application into an engaging and interactive number guessing platform.

</div>

---

<div id="project-structure">

## 📂 Project Structure

```text
Guess-Master-Number-Guessing-Game/
│
├── screenshots/
│   ├── login.png
│   ├── levels.png
│   ├── game-screen.png
│   ├── hints.png
│   └── scoreboard.png
│
├── guess_master.py
│
├── game_database.db
│
└── README.md
```

</div>

---

<p align="center">
⭐ If you found this project useful, consider giving it a star!
</p>

<p align="center">
🎯 THINK SMART. GUESS RIGHT. SCORE HIGH!
</p>
