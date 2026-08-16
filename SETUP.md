# DSA Study Setup Guide

This is your one-time setup so you can start coding today. Follow it top to bottom — shouldn't take more than 30–45 minutes.

## 1. Install Python

1. Go to https://www.python.org/downloads/ and download the latest Python 3 installer for Windows.
2. Run the installer. **Important:** on the first screen, check the box **"Add python.exe to PATH"** before clicking Install — this is the step people usually miss.
3. Verify it worked: open Command Prompt (search "cmd" in the Start menu) and type:
   ```
   python --version
   ```
   You should see something like `Python 3.12.x`. If it says "not recognized," restart your PC (PATH changes need a restart to take effect) and try again.

## 2. Install VS Code (your code editor)

1. Go to https://code.visualstudio.com/ and download/install VS Code for Windows.
2. Open VS Code, click the Extensions icon in the left sidebar (or press `Ctrl+Shift+X`), and install:
   - **Python** (by Microsoft) — gives you syntax highlighting, IntelliSense, and lets you run Python files
   - **Pylance** (usually installs automatically with the Python extension) — better autocomplete and error-checking
3. That's it — no need for extra extensions to start. You can add more later if you want.

## 3. Open your practice folder in VS Code

1. In VS Code: **File → Open Folder** → select the `DSA-Practice` folder on your Desktop (the one this guide is in).
2. Open `solutions/week01_python_basics/practice.py` to confirm everything works.
3. To run a Python file: click the ▶️ "Run" button in the top-right corner of the editor (appears once you have a `.py` file open), or right-click in the file and choose "Run Python File in Terminal."

## 4. Set up LeetCode

1. Create a free account at https://leetcode.com/ (sign up with Google/GitHub is fastest).
2. Set your preferred language to **Python3** in your account settings — this makes sure code templates default to Python when you open a problem.
3. Bookmark these for later in your prep:
   - https://leetcode.com/studyplan/ — official structured study plans
   - https://takeuforward.org/strivers-a2z-dsa-course/ — Striver's A2Z sheet (free, matches this plan's topic order closely)

## 5. (Optional but recommended) Track your solutions with Git + GitHub

This isn't required, but it's a nice way to see your progress build up over months, and some recruiters like seeing an active GitHub.

1. Install Git for Windows: https://git-scm.com/download/win (default options are fine).
2. In VS Code, open a terminal (`` Ctrl+` ``) with the `DSA-Practice` folder open, and run:
   ```
   git init
   git add .
   git commit -m "Start DSA prep"
   ```
3. Create a free account at https://github.com/ if you don't have one, create a new repository (e.g. `dsa-practice`), and follow GitHub's instructions to push your existing folder (`git remote add origin ...` then `git push`).
4. From then on, after solving problems: `git add .` → `git commit -m "Week 2: arrays"` → `git push`.

## 6. How this folder is organized

```
DSA-Practice/
  SETUP.md              ← this file
  progress-tracker.md   ← checklist matching your 21-week plan
  notes-template.md     ← copy this into a new folder each week for topic notes
  solutions/
    week01_python_basics/
      practice.py        ← starter file for Week 1, already has your first tasks in it
    week02_arrays_strings/   ← create this yourself when you get there, same pattern
    ...
```

As you move through each week: create a new folder under `solutions/` named like `week02_arrays_strings`, copy `notes-template.md` into it, and drop your `.py` solution files in there as you go. Naming a file after the problem (e.g. `two_sum.py`, `valid_anagram.py`) makes it easy to find later.

## 7. You're set — what to do right now

1. Open `solutions/week01_python_basics/practice.py` in VS Code.
2. Read the comments at the top and do the first task.
3. Check off Week 1 in `progress-tracker.md` once you've done the must-do problems from the study plan.
