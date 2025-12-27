import os

HIGHSCORE_FILE = "snake_game/highscores.txt"

def load_highscore():
    if not os.path.exists(HIGHSCORE_FILE):
        return ("---", 0)

    with open(HIGHSCORE_FILE, "r") as f:
        name = f.readline().strip()
        score = int(f.readline().strip())
        return (name, score)

def save_highscore(name, score):
    best_name, best_score = load_highscore()
    if score > best_score:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(f"{name}\n{score}")
