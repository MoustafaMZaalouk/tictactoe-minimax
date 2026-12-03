# Tic-Tac-Toe with a Minimax Computer Player

A console Tic-Tac-Toe game in Python (standard library only). You play X or O against a computer that picks its moves with minimax over the full game tree.

*AI-assisted educational project.* Originally a university Python exercise (March 2024), refactored and tested in December 2026.

## Run
```
python tictactoe.py
```
Positions are numbered 1-9, left to right, top to bottom. X always moves first.

## Test
```
python test_tictactoe.py
```
The test walks every possible human move sequence against the computer, playing as X and as O, and checks that the computer never loses (782 complete games checked in the last run). It also checks that the computer takes an immediate win and blocks an immediate loss.

## What changed from the original script
- The original minimax simulated the opponent's turns with the computer's own mark, so the computer did not model the human correctly. Fixed: the minimizing side now plays the human's mark.
- Global state and recursion for invalid input were replaced by a loop and plain functions.
- The computer can now also play first when you choose O.

## Limitations
- Plain minimax without alpha-beta pruning. It is fast enough for a 3x3 board but would not scale to larger boards.
- Text interface only, no GUI.
