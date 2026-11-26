import os

# one line, at most 200 characters: rename a planet and say why
line = (
    "Jupiter is now 'The Bouncer' — "
    "its gravity flings asteroids away from the inner planets "
    "like drunks from a club."
)
assert len(line) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
