import os

HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            try:
                return int(f.read())
            except ValueError:
                return 0
    return 0

def save_highscore(score):
    high = load_highscore()
    if score > high:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(score))
        return score
    return high
