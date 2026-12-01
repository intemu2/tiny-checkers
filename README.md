# Tiny Checkers

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![make.fun](https://img.shields.io/badge/make.fun-tiny--checkers-orange.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A tiny checkers engine in 4 KB of Python for the [Tiny Checkers](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty on make.fun.

`main.py` (4,094 bytes) is a complete English draughts engine: 32-square
bitboards, alpha-beta search with a transposition table, capture-only
quiescence, and a material + piece-square + mobility evaluation. It plays
against the house ladder through the `MAKEFUN_ENV_URL` environment.

Run it with the environment URL set:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Standard library only. No network access except the game environment.
