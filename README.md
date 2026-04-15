# Sudoku CSP Solver

A Sudoku solver implemented as a Constraint Satisfaction Problem (CSP) using backtracking search, forward checking, and AC-3 arc consistency.

## How It Works

The solver combines three techniques:

- **AC-3**: Runs at startup to prune all cell domains before search begins, and incrementally after each assignment.
- **Forward Checking**: After every assignment, removes the placed value from all peer domains and backtracks immediately if any domain becomes empty.
- **MRV Heuristic**: Always selects the unassigned cell with the fewest remaining legal values, keeping the search tree as small as possible.

## Usage

Place your board in a `.txt` file — 9 lines, 9 digits each, `0` for empty cells — then run:

```bash
python sudoku_csp.py                        # solves easy, medium, hard, expert
python sudoku_csp.py easy.txt hard.txt      # solve specific boards
```

## Results

| Board  | Backtrack Calls | Backtrack Failures |
|--------|-----------------|--------------------|
| Easy   | 1               | 0                  |
| Medium | 143             | 84                 |
| Hard   | 39,223          | 39,158             |
| Expert | 8,574           | 8,509              |

Easy boards are solved purely through constraint propagation with no real search. Harder boards with fewer clues force deeper backtracking, as seen with the hard board (a 17-clue minimal puzzle).

## Course

AI2002 – Artificial Intelligence, FAST-NUCES CFD Campus, Spring 2026