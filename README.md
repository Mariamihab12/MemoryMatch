# Memory Match Game 🧠

A desktop-based Memory Match Game developed using Python and Tkinter.

The game challenges players to find matching pairs of cards while tracking their score, attempts, and completion time. Players can choose between three difficulty levels and view a leaderboard showing the best results for each difficulty.

## Features

- **Player Name:** Enter your name before starting a game.
- **Three Difficulty Levels:**
  - Easy: 3 × 4 board (6 pairs).
  - Medium: 4 × 4 board (8 pairs).
  - Hard: 4 × 6 board (12 pairs).
- **Card Matching:** Flip cards and find matching pairs.
- **Scoring System:** Calculate scores based on difficulty, matched pairs, extra attempts, and elapsed time. Scores cannot be negative.
- **Game Statistics:** Display current score, attempts, matched pairs, remaining pairs, and elapsed time during gameplay.
- **Timer:** Starts automatically when the player selects the first card.
- **Results Screen:** Display the player's name, difficulty, final score, attempts, and completion time.
- **Play Again:** Start a new game using the same settings.
- **JSON Data Storage:** Save player results locally, including score, time, and attempts.
- **Leaderboard:** Display saved results with ranking, player name, difficulty, score, time, and attempts.
- **Difficulty Filter:** Filter leaderboard results by Easy, Medium, or Hard.
- **Leaderboard Sorting:** Rank results by highest score, then fastest completion time, and finally fewest attempts within each difficulty.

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
│   └── requirements.md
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
7. Monitor your score, attempts, matched pairs, remaining pairs, and time.
8. View your final results.
9. Visit the Leaderboard to compare saved results.
## Scoring System

The scoring system considers difficulty, matched pairs, extra attempts, and elapsed time.

### Scoring Formula

```text
Base Score = Matched Pairs × Difficulty Multiplier × 100

Extra Attempts = max(0, Attempts - Matched Pairs)

Attempts Penalty = Extra Attempts × 10

Time Penalty = Elapsed Time × 2

Final Score = max(0, Base Score - Attempts Penalty - Time Penalty)
```

### Difficulty Multipliers

- Easy: 1
- Medium: 1.5
- Hard: 2

Higher difficulty levels receive higher base scores to reward the additional challenge.

### Scoring Examples

| Difficulty | Matched Pairs | Attempts | Time | Final Score |
|---|---:|---:|---:|---:|
| Easy | 6 | 8 | 60 seconds | 460 |
| Medium | 8 | 10 | 50 seconds | 1080 |
| Hard | 12 | 15 | 100 seconds | 2170 |

**Example Calculation – Easy:**

```text
Base Score = 6 × 1 × 100 = 600

Extra Attempts = 8 - 6 = 2

Attempts Penalty = 2 × 10 = 20

Time Penalty = 60 × 2 = 120

Final Score = 600 - 20 - 120 = 460
```

### Scoring Design Decisions

- Each matched pair contributes 100 base points before applying the difficulty multiplier.
- Higher difficulty multipliers reward players for completing more challenging levels.
- Each extra attempt reduces the score by 10 points to encourage accuracy.
- Each elapsed second reduces the score by 2 points to encourage faster completion.
- The final score cannot be negative.

The scoring values are design choices intended to balance difficulty, accuracy, and completion time.

The score is recalculated during gameplay. Extra attempts and elapsed time reduce the score, while matching additional pairs increases the base score.

## Data Storage

Player results are stored locally in:

```text
data/results.json
```

Each saved result includes:

- Player name
- Difficulty
- Score
- Completion time
- Number of attempts

## Testing

The project includes separate test scripts for:

- Card functionality
- Board generation
- Game logic and integration
- Scoring system
- Result management
- Leaderboard sorting and filtering

Run an individual test using:

```bash
python testresult.py
```

## Author

**Mariam Ihab Ahmed Gabr**

GitHub: [Mariamihab12](https://github.com/Mariamihab12)