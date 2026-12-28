# Memory Match Game – Requirements

## 1. Project Overview

A single-player Memory Match Game developed using Python and Object-Oriented Programming (OOP).

The objective is to find all matching pairs of cards while tracking the player's score, attempts, and completion time.

## 2. Difficulty Levels

The game provides three difficulty levels:

- **Easy:** 3 × 4 board (6 pairs).
- **Medium:** 4 × 4 board (8 pairs).
- **Hard:** 4 × 6 board (12 pairs).

## 3. Functional Requirements

### 3.1 Main Menu
- Display the main menu.
- Allow the player to start a new game.
- Allow the player to access the leaderboard.
- Provide an exit option.

### 3.2 Player Name Validation
- Allow the player to enter a name before starting.
- Validate the entered name.

### 3.3 Difficulty Selection
- Allow the player to select Easy, Medium, or Hard.
- Generate the board according to the selected difficulty.

### 3.4 Board Generation
- Generate a board containing pairs of matching cards.
- Randomly shuffle card positions.
- Ensure each card value appears exactly twice.

### 3.5 Card Matching
- Allow the player to reveal two cards.
- Check whether the selected cards match.
- Keep matched cards visible.
- Hide unmatched cards after a short delay.
- Prevent invalid card selections.

### 3.6 Game Statistics
Display the following information during gameplay:

- Current score.
- Number of attempts.
- Number of matched pairs.
- Number of remaining pairs.
- Elapsed time.

### 3.7 Timer
- Start the timer when the player selects the first card.
- Track the elapsed time during gameplay.
- Stop the timer when the game is completed.

### 3.8 Scoring System
Calculate the score based on:

- Selected difficulty.
- Number of matched pairs.
- Extra attempts.
- Elapsed time.

The score must always be non-negative.

### 3.9 Results Screen
Display the following information after completing the game:

- Player name.
- Selected difficulty.
- Final score.
- Number of attempts.
- Completion time.

### 3.10 JSON Persistence
- Save completed game results in a JSON file.
- Store player name, difficulty, score, completion time, and attempts.
- Allow previously saved results to be loaded.

### 3.11 Leaderboard
- Display player rankings.
- Show player name, difficulty, score, time, and attempts.
- Filter results by difficulty.
- Sort results by highest score.
- Break score ties using faster completion time.
- Break remaining ties using fewer attempts.

### 3.12 Restart and Exit Controls
- Allow the player to start another game using the same settings.
- Allow the player to return to the main menu.
- Allow the player to exit the application.

## 4. Technologies

- Python
- Object-Oriented Programming (OOP)
- Tkinter
- JSON
- Git
- GitHub

## 5. Testing Requirements

The project includes separate tests for:

- Card functionality.
- Board generation.
- Game logic.
- Scoring calculations.
- Result management.
- Leaderboard sorting and filtering.