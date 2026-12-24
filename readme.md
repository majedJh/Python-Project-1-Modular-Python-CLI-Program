# Modular Python CLI Program (EPR-03)

A modular command-line Python program developed for the "Introduction to Programming" (EPR) course at Goethe University Frankfurt (Winter Semester 2026/27). It provides a looping text menu that connects three standalone modules: a course-page launcher, a step-by-step decimal-to-base converter, and a Chaos Game drawing script using Turtle graphics.

**Date:** [14/11/2026]

## Table of contents

- [Overview](#overview)
  - [Functionality](#functionality)
  - [Screenshot](#screenshot)
- [Build process](#build-process)
  - [Built with](#built-with)
  - [What I learned](#what-i-learned)
  - [Continued development](#continued-development)

## Overview

### Functionality

- **Main menu controller (`main`):**
  - Displays a CLI menu allowing users to select `c` (course launcher), `d` (base converter), `t` (chaos turtle), or `e` (exit program), handling case-insensitive input and invalid entries.
  - Returns to the main menu automatically after a selected subprogram completes so the user does not have to restart the script.
- **Course pages module (`epr_03_course_pages_module.py`):**
  - Prompts for a course shortcut (`EPR`, `STO`, `DisMod`, or `EMS`, case-insensitive) with input validation.
  - Opens the corresponding Moodle course page in a new browser tab using `webbrowser.open_new_tab`.
  - Returns `True` once executed and includes a standalone `if __name__ == "__main__":` entry point.
- **Decimal-to-base converter (`epr_03_dec_to_base_calc_module.py`):**
  - Accepts a positive base-10 integer and a target base between `2` and `36`, mapping remainders to `0-9` and `A-Z`.
  - Separates digit checks from numeric range checks during input validation.
  - Prints each division step in the console (`<current> : <base> = <quotient> Rest <remainder> (<digit>)`), reverses the collected remainders, and returns the converted string.
  - Includes a standalone `if __name__ == "__main__":` test block.
- **Chaos turtle module (`epr_03_turtle_module.py`):**
  - Collects and validates starting coordinates (`x`, `y`) and the number of iterations (`n`) via `InputChaosTurtle`.
  - Defines three fixed triangle vertices inside `chaosTurtle` (`(-100, 0)`, `(0, 50)`, `(40, 10)`).
  - Iteratively chooses a random vertex, jumps halfway from the current position toward that vertex with the pen lifted, and draws a dot of size `10` (approximating a Sierpinski triangle at higher iteration counts).
  - Includes a standalone `if __name__ == "__main__":` test block running `chaosTurtle(15, (0, 0))` and keeping the window open with `turtle.Screen().exitonclick()`.

### Screenshot

![Project screenshot](screenshots/Screenshot%202026-12-24%20133924.png)

![Project screenshot](screenshots/Screenshot%202026-12-24%20133956.png)

## Build process

### Built with

- Python 3.12+
- `webbrowser` (standard library)
- `turtle` (standard library)
- `random` (standard library)

### What I learned

- Organizing multi-part programs into separate reusable Python modules, importing specific functions into a central entry file, and using `if __name__ == "__main__":` blocks so each module can be executed and tested independently.
- Using structural pattern matching (`match`/`case`) to route menu selections and course shortcuts cleanly.
- Implementing base conversion from scratch with `divmod()`, accumulating remainders in a list, and reversing them with `"".join(reversed(...))` to produce the final representation.
- Separating string validation (`.isdigit()`) from integer range comparisons to prevent type errors when evaluating user input.
- Controlling `turtle` graphics without connecting lines (`penup()`, `goto()`, `dot()`) and combining it with `random.choice()` to simulate the Chaos Game midpoint rule.

### Continued development

- Replace the recursive call to `runMainProgram()` in the main menu with a standard `while` loop to avoid growing the call stack across repeated menu runs.
- Handle `0` as a valid input in `decimalToBasis()` so it returns `"0"` instead of an empty string (which currently causes `if converted:` in the main menu to skip restarting), and add a dedicated `decimal_to_octal()` wrapper calling `decimalToBasis` for base `8`.
- Combine numeric parsing and range validation into single `try`/`except ValueError` loops so invalid non-numeric retries after an out-of-range input do not raise errors.
- Allow negative coordinates for `x` and `y` in `InputChaosTurtle()`, pass arguments directly into the module functions instead of calling `input()` inside them (making automated testing easier), and manage closing/resetting the `turtle` window cleanly when triggered from the main menu.
- Replace the `match` block in `openCourseWindow()` with a dictionary lookup mapping course shortcuts to URLs, so adding new courses requires minimal code changes.
- Refactor function and variable names to follow PEP 8 `snake_case` conventions consistently across all modules, and add proper documentation strings for helper functions in `main`.
