# Wi-Fi Password Punchline Sprint — Full Bars, Rent Due

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/berkahmuse/wifi1111-berkahmuse-2/rank.svg)](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/berkahmuse/wifi1111-berkahmuse-2/reward.svg)](https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

Competition: https://make.fun/c/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078

## Idea

The password itself becomes the landlord's monthly reminder: every
successful login doubles as a rent notice, delivered with full signal
bars. One setup, one snap, nothing explained twice.

## Running it

```sh
python3 main.py
```

Writes the one-line entry to `/output/entry.txt`. For a local check:

```sh
OUTPUT_DIR=/tmp/wifi-b2 python3 main.py
cat /tmp/wifi-b2/entry.txt
```

Standard library only, deterministic, a single UTF-8 line inside the
1-140 character gate.
