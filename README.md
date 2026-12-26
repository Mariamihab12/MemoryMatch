# Memory Match Game 🧠

A desktop-based Memory Match Game developed using Python and Tkinter.

The game challenges players to find matching pairs of cards while tracking their score and completion time. Players can choose between three difficulty levels and view the leaderboard after playing.

## Features

- **Player Name:** Enter your name before starting a game.
- **Three Difficulty Levels:**
  - Easy: 3 × 4 board (6 pairs).
  - Medium: 4 × 4 board (8 pairs).
  - Hard: 4 × 6 board (12 pairs).
- **Card Matching:** Flip cards and find matching pairs.
- **Scoring System:** Earn 10 points for every matching pair.
- **Timer:** Track the time taken to complete the game.
- **Results Screen:** Display the player's name, difficulty, final score, and completion time.
- **Play Again:** Start a new game using the same settings.
- **JSON Data Storage:** Save player results locally.
- **Leaderboard:** Display saved results ranked by score.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Tkinter
- JSON
- Git and GitHub

## Project Structure

```text
MemoryMatch/
│
├── game/
│   ├── card.py
│   ├── board.py
│   ├── game.py
│   ├── scoring.py
│   └── result_manager.py
│
├── gui/
│   ├── game_screen.py
│   └── leaderboard_screen.py
│
├── data/
│   └── results.json
│
├── docs/
│
├── tests/
│
├── main.py
├── testcard.py
├── testboard.py
├── testgame.py
├── testscoring.py
├── testresult.py
└── testleaderboard.py
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Mariamihab12/MemoryMatch.git
```

### 2. Navigate to the Project Directory

```bash
cd MemoryMatch
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Run the Game

```bash
python main.py
```

## How to Play

1. Launch the game.
2. Select **Start Game**.
3. Enter your player name.
4. Choose a difficulty level.
5. Flip two cards to find matching pairs.
6. Match all pairs to complete the game.
7. View your final score and completion time.
8. Visit the Leaderboard to see saved results.

## Data Storage

Player results are stored locally in:

```text
data/results.json
```

The saved information includes the player name, difficulty level, score, and completion time.

## Testing

The project includes separate test scripts for:

- Card functionality
- Board generation
- Game logic
- Scoring system
- Result management
- Leaderboard sorting

Run an individual test using:

```bash
python testresult.py
```

## Author

**Mariam Ihab Ahmed Gabr**

GitHub: [Mariamihab12](https://github.com/Mariamihab12)
