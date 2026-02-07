import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HIGHSCORE_FILE = os.path.join(BASE_DIR, "highscores.txt")

MAX_SCORES = 10


def load_highscores() -> list[tuple[str, int]]: #Отваря файла и извлича записаните рекорди
    scores = []

    if not os.path.exists(HIGHSCORE_FILE):
        return scores

    with open(HIGHSCORE_FILE, "r") as f:
        for line in f:
            try:
                name, score = line.strip().split(",")
                scores.append((name, int(score)))
            except ValueError:
                continue  # пропускаме счупени редове

    return scores


def save_highscore(name, score) -> None:
    scores = load_highscores()

    #Добавяме новия резултат
    scores.append((name, score))

    #Сортираме
    scores.sort(key=lambda x: x[1], reverse=True)

    #Пазим само TOP 10
    scores = scores[:MAX_SCORES]

    #Запис
    os.makedirs(os.path.dirname(HIGHSCORE_FILE), exist_ok=True)
    with open(HIGHSCORE_FILE, "w") as f:
        for name, score in scores:
            f.write(f"{name},{score}\n")


def get_best_score() -> tuple[str, int]: #Взима само най-добрият резултат
    scores = load_highscores()
    return scores[0] if scores else ("---", 0)
