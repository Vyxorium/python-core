# Phase 1 - week1: python core 

- set up your **Python development environment **
    - (venv) python virtual environment
    - Git repository
    - main.py
    - a working program that runs inside the virtual environment


## Task 1 — Set up Python Core
Run these commands:
```bash
cd ~/Documents/my-roadmap/python-core

python3 --version

python3 -m venv venv

source venv/bin/activate
```

main.py:

```py
def main() -> None:
    print("AI Telegram Bot Developer")
    print("Phase 1: Python Core Started")


if __name__ == "__main__":
    main()
```

output : ```
AI Telegram Bot Developer
Phase 1: Python Core Started```


## Task 2 — Understand Python virtual environments
A virtual environment keeps project dependencies separate from your system Python.

With your environment activated, run:
```
which python
```

Then:
```
pip list
```

Observe the output.

Exercise: Install one package inside your virtual environment:
```
pip install httpx
```

Verify installation:
```
pip show httpx
```