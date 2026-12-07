import csv
import hashlib
import os
import random

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LEVELS_FILE = os.path.join(BASE_DIR, "levels.csv")
PLAYERS_FILE = os.path.join(BASE_DIR, "players.csv")
PLAYER_FIELDS = ["username", "password", "level"]


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def load_levels():
    # utf-8-sig also handles files saved by Excel (which adds a BOM)
    with open(LEVELS_FILE, newline="", encoding="utf-8-sig") as f:
        levels = []
        for row in csv.DictReader(f):
            levels.append({
                "level": int(row["level"]),
                "name": row["name"],
                "min": int(row["min"]),
                "max": int(row["max"]),
                "score": int(row["score"]),
            })
    return sorted(levels, key=lambda l: l["level"])


def load_players():
    if not os.path.exists(PLAYERS_FILE):
        return []
    with open(PLAYERS_FILE, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save_players(players):
    with open(PLAYERS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=PLAYER_FIELDS)
        writer.writeheader()
        writer.writerows(players)


def login_or_register():
    """Log the user in, or register them if they are new.

    Returns the player dict, or None if the password was wrong.
    """
    players = load_players()
    while True:
        username = input("Username: ").strip()
        if username:
            break
    while True:
        password = input("Password: ").strip()
        if password:
            break
        print("Password cannot be empty.")
    hashed = hash_password(password)

    for p in players:
        if p["username"] == username:
            if p["password"] == hashed:
                print(f"\nWelcome back, {username}!")
                return p
            print("Wrong password.")
            return None

    # New user
    player = {"username": username, "password": hashed, "level": "1"}
    players.append(player)
    save_players(players)
    print(f"\nRegistered successfully. Welcome, {username}! The game starts at level 1.")
    return player


def update_progress(player, new_level):
    players = load_players()
    for p in players:
        if p["username"] == player["username"]:
            p["level"] = str(new_level)
    save_players(players)
    player["level"] = str(new_level)


def play_level(level):
    """Play one level. Returns True if the player won, False if they quit."""
    secret = random.randint(level["min"], level["max"])
    print(f"\n--- Level {level['level']}: {level['name']} ---")
    print(f"Guess a number between {level['min']} and {level['max']} "
          f"(type q to quit). Level score: {level['score']}")
    attempts = 0
    while True:
        text = input("Your guess: ").strip()
        if text.lower() == "q":
            return False
        try:
            guess = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if not level["min"] <= guess <= level["max"]:
            print(f"Out of range. Pick a number between {level['min']} and {level['max']}.")
            continue
        attempts += 1
        if guess < secret:
            print("Higher!")
        elif guess > secret:
            print("Lower!")
        else:
            print(f"Well done! You got it in {attempts} guesses. +{level['score']} points")
            return True


def get_saved_level(player):
    """Read the saved level, falling back to 1 if the value is missing or invalid."""
    try:
        return max(1, int(player["level"]))
    except (TypeError, ValueError):
        return 1


def main():
    levels = load_levels()
    player = None
    while player is None:
        player = login_or_register()

    total = 0
    current = get_saved_level(player)

    if current > len(levels):
        again = input("You have finished all levels! Start over? (y/n): ").lower()
        if again != "y":
            return
        current = 1
        update_progress(player, 1)

    while current <= len(levels):
        level = levels[current - 1]
        if not play_level(level):
            print(f"\nProgress saved. Next time you will continue from level {current}.")
            break
        total += level["score"]
        current += 1
        update_progress(player, current)
    else:
        print("\nCongratulations! You finished all levels.")

    print(f"Score this session: {total}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye! Your progress is saved.")
