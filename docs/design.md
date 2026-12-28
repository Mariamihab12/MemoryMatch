# Design Decisions

## 1. Card State Representation

Two approaches were considered for representing card states:

- **Boolean attributes:** Use separate `is_revealed` and `is_matched` Boolean attributes.
- **Enum state:** Use a single state variable with values such as HIDDEN, REVEALED, and MATCHED.

The project uses Boolean attributes because they provide a simple and readable way to track whether a card is visible and whether it has been matched.

The `reveal()`, `hide()`, and `mark_matched()` methods control card state and prevent matched cards from being hidden again.

## 2. Random Shuffling

Two approaches were considered for randomizing card positions:

- **random.shuffle():** Randomly rearranges the existing list in place.
- **random.sample():** Creates a new list containing the elements in random order.

The project uses `random.shuffle()` because it directly rearranges the existing card list without requiring another list.

The board creates exactly two Card objects for each value and shuffles the cards whenever a new Board instance is created.

## 3. Board Generation and Validation

The Board class is responsible for creating and organizing cards.

It receives the number of rows, columns, and unique card values. Each value is used to create exactly two Card objects.

The constructor validates that the total number of cards matches the requested board dimensions. If the dimensions are inconsistent with the supplied values, a `ValueError` is raised.

This keeps board generation separate from the game logic and ensures that each valid board contains matching pairs.
## 4. How the GUI Learns of Changes

Two approaches were considered for updating the graphical user interface:

- **Direct event-driven updates:** Tkinter button commands call methods that execute game logic and explicitly update the interface.
- **Observer Pattern:** The game logic notifies registered observers whenever its state changes, allowing the GUI to update automatically.

The project uses direct event-driven updates through Tkinter callbacks because this approach is simple and suitable for the size of the application.

When a player clicks a card button, its command calls the `select_card()` method in `GameScreen`. This method communicates with the `Game` class to process the selection, then updates the corresponding buttons and statistics using Tkinter's `config()` method.

The application also uses Tkinter's `after()` method to schedule timer updates and hide unmatched cards after a short delay.

This approach keeps the game logic inside the `Game` class while allowing the GUI to control how changes are displayed.
## 5. scoring function
The scoring system was designed to reward players for completing more pairs while encouraging accuracy and faster completion.

- **Difficulty Multipliers:** Easy = 1, Medium = 1.5, and Hard = 2. Higher difficulty levels receive higher base scores to reward the additional challenge.
- **Base Score (100 points):** Each matched pair contributes 100 points before applying the difficulty multiplier.
- **Attempts Penalty (10 points):** Each attempt beyond the minimum required number of pairs reduces the score by 10 points. This encourages accurate matching.
- **Time Penalty (2 points per second):** Each elapsed second reduces the score by 2 points, encouraging faster completion.
- **Minimum Score (0):** The final score cannot be negative.

#### Scoring Examples

| Difficulty | Pairs | Attempts | Time | Final Score |
|---|---:|---:|---:|---:|
| Easy | 6 | 8 | 60 seconds | 460 |
| Medium | 8 | 10 | 50 seconds | 1080 |
| Hard | 12 | 15 | 100 seconds | 2170 |

These values are design choices intended to balance difficulty, accuracy, and completion time.