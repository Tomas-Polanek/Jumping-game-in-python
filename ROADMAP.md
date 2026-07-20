# Roadmap: Python from zero → 2D platformer

My learning path, split into phases. Each phase has a concrete "done when…" test.

---

## PHASE 0 — Environment setup ✅
- [x] Python installed (3.14.6, launched via `py`)
- [x] VS Code + working terminal
- [x] Can run a `.py` file and see output
- **Done when:** you print "Hello" and run it yourself. ✅

## PHASE 1 — Language basics ✅
- [x] Variables and data types (int, float, str, bool)
- [x] Output (`print`) and f-strings
- [x] Comparison operators
- [x] Conditions (`if` / `elif` / `else`)
- **Done when:** you write a small program that asks and reacts. ✅

## PHASE 2 — Loops and collections ✅
- [x] `input()` + `int()` conversion
- [x] `while` loop — number guessing game ✅
- [x] `for` loop + `range()`
- [x] Lists + `append`/`insert`
- [x] Dictionaries + reading/updating/adding + `.items()`
- **Done when:** you write a program that walks through a list. ✅

## PHASE 3 — Functions and organization ✅
- [x] Own functions (`def`, parameters, `return`, `None`)
- [x] Splitting a program into functions (guessing game → `hadanka(secret)`)
- [x] Importing modules (`import random`)
- **Done when:** you rewrite an earlier program so the logic lives in functions. ✅

## PHASE 4 — Objects (classes) ✅
- [x] What a class and an object are
- [x] Attributes and methods (`__init__`, `self`)
- [x] Why it's useful for games (player = object, independent data)
- **Done when:** you create a class (e.g. `Player`) with attributes and a method. ✅

## PHASE 5 — First window with pygame ✅
- [x] Installing pygame (pygame-ce)
- [x] Game loop
- [x] Window, colors, drawing a rectangle
- [x] Closing the window
- **Done when:** you have a window with a moving square. ✅

## PHASE 6 — Controls and movement ✅
- [x] Reading keys (`key.get_pressed()`)
- [x] Player movement in all directions + diagonals
- [x] Walls / window boundaries
- **Done when:** the square moves with the arrow keys. ✅

## PHASE 7 — Platformer physics (in progress)
- [x] Gravity (velocity-based, accelerating fall)
- [x] Jump (Space, only from the ground)
- [ ] Platforms + collision detection (landing)
- **Done when:** the player jumps and stands on a platform.

## PHASE 8 — From prototype to game
- [ ] More platforms / a level
- [ ] Goal / collecting / losing (falling down)
- [ ] Score or lives
- **Done when:** you can "win" and "lose".

## PHASE 9 — Polish (optional)
- [ ] Sprites instead of squares
- [ ] Sounds
- [ ] Menu / restart

---

**Where I am now:** PHASE 7 — platforms and collisions. (Phases 0–6 done in the first 8 days, 2026-07-13 → 20.)
