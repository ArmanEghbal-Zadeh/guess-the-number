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
    with open(LEVELS_FILE, newline="", encoding="utf-8") as f:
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
    with open(PLAYERS_FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_players(players):
    with open(PLAYERS_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=PLAYER_FIELDS)
        writer.writeheader()
        writer.writerows(players)


def login_or_register():
    """کاربر را وارد می‌کند؛ اگر وجود نداشت ثبت‌نام می‌کند. دیکشنری بازیکن را برمی‌گرداند."""
    players = load_players()
    while True:
        username = input("نام کاربری: ").strip()
        if username:
            break
    password = input("رمز عبور: ").strip()
    hashed = hash_password(password)

    for p in players:
        if p["username"] == username:
            if p["password"] == hashed:
                print(f"\nخوش برگشتی {username}!")
                return p
            print("رمز اشتباه است.")
            return None

    # کاربر جدید
    player = {"username": username, "password": hashed, "level": "1"}
    players.append(player)
    save_players(players)
    print(f"\nثبت‌نام انجام شد. خوش آمدی {username}! بازی از مرحله اول شروع می‌شود.")
    return player


def update_progress(player, new_level):
    players = load_players()
    for p in players:
        if p["username"] == player["username"]:
            p["level"] = str(new_level)
    save_players(players)
    player["level"] = str(new_level)


def play_level(level):
    """یک مرحله را بازی می‌کند. True اگر برنده شد، False اگر خارج شد."""
    secret = random.randint(level["min"], level["max"])
    print(f"\n--- مرحله {level['level']}: {level['name']} ---")
    print(f"عددی بین {level['min']} تا {level['max']} حدس بزن (برای خروج q بزن). "
          f"امتیاز مرحله: {level['score']}")
    attempts = 0
    while True:
        text = input("حدس تو: ").strip()
        if text.lower() == "q":
            return False
        if not text.lstrip("-").isdigit():
            print("لطفاً یک عدد وارد کن.")
            continue
        guess = int(text)
        attempts += 1
        if guess < secret:
            print("بیشتر!")
        elif guess > secret:
            print("کمتر!")
        else:
            print(f"آفرین! بعد از {attempts} حدس درست گفتی. +{level['score']} امتیاز")
            return True


def main():
    levels = load_levels()
    player = None
    while player is None:
        player = login_or_register()

    total = 0
    current = int(player["level"])

    if current > len(levels):
        again = input("همه مرحله‌ها را تمام کرده‌ای! از اول شروع کنیم؟ (y/n): ").lower()
        if again != "y":
            return
        current = 1
        update_progress(player, 1)

    while current <= len(levels):
        level = levels[current - 1]
        if not play_level(level):
            print(f"\nپیشرفتت ذخیره شد؛ دفعه بعد از مرحله {current} ادامه می‌دهی.")
            break
        total += level["score"]
        current += 1
        update_progress(player, current)
    else:
        print("\nتبریک! همه مرحله‌ها را تمام کردی.")

    print(f"امتیاز این نشست: {total}")


if __name__ == "__main__":
    main()
