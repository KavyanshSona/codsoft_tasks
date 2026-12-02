"""Rock Paper Scissors - Pro Edition - CodSoft Python Internship Project."""
import os
import random

STATS_FILE = "rps_stats.txt"
NAMES = {1: "Rock", 2: "Paper", 3: "Scissors"}


def read_int(prompt):
    """Returns an integer, or -1 if the input is not a number."""
    try:
        return int(input(prompt))
    except ValueError:
        return -1


class RPSGame:
    def __init__(self):
        self.user_score = 0
        self.comp_score = 0
        self.draws = 0
        self.total_games = 0
        self.choice_stats = {"Rock": 0, "Paper": 0, "Scissors": 0}
        print("=" * 36)
        print("  ROCK PAPER SCISSORS - PRO EDITION")
        print("  CODSOFT PYTHON INTERNSHIP PROJECT")
        print("=" * 36)
        self.load_stats()

    @staticmethod
    def get_winner(user, comp):
        """Returns 0 for a draw, 1 if the user wins, 2 if computer wins."""
        if user == comp:
            return 0
        if (user, comp) in ((1, 3), (2, 1), (3, 2)):
            return 1
        return 2

    def save_stats(self):
        with open(STATS_FILE, "w") as f:
            f.write(f"Total Games: {self.total_games}\n")
            f.write(f"User Wins: {self.user_score}\n")
            f.write(f"Computer Wins: {self.comp_score}\n")
            f.write(f"Draws: {self.draws}\n")

    @staticmethod
    def load_stats():
        if os.path.exists(STATS_FILE):
            print("\n--- PREVIOUS STATS LOADED ---")
            with open(STATS_FILE) as f:
                print(f.read(), end="")

    @staticmethod
    def show_rules():
        print("\n--- RULES ---")
        print("1. Rock crushes Scissors")
        print("2. Scissors cuts Paper")
        print("3. Paper covers Rock")
        print("Best of 5 rounds wins the match!")

    def play_match(self):
        rounds = 5
        user_match = comp_match = 0
        print(f"\nStarting Best of {rounds} Match!")
        for i in range(1, rounds + 1):
            print(f"\n--- Round {i} ---")
            user = read_int("Choose: 1.Rock 2.Paper 3.Scissors: ")
            if user not in NAMES:
                print("Invalid! Round skipped.")
                continue

            comp = random.randint(1, 3)
            self.choice_stats[NAMES[user]] += 1
            self.total_games += 1
            print(f"You: {NAMES[user]} | Computer: {NAMES[comp]}")

            result = self.get_winner(user, comp)
            if result == 0:
                print(">> It's a DRAW!")
                self.draws += 1
            elif result == 1:
                print(">> YOU WIN this round!")
                self.user_score += 1
                user_match += 1
            else:
                print(">> COMPUTER WINS this round!")
                self.comp_score += 1
                comp_match += 1

        print("\n=== MATCH RESULT ===")
        print(f"You Won: {user_match} Rounds")
        print(f"Computer Won: {comp_match} Rounds")
        if user_match > comp_match:
            print(">>> YOU ARE THE MATCH WINNER! <<<")
        elif comp_match > user_match:
            print(">>> COMPUTER WINS THE MATCH! <<<")
        else:
            print(">>> MATCH DRAW! <<<")
        self.save_stats()

    def show_analytics(self):
        print("\n--- GAME ANALYTICS ---")
        print(f"Total Rounds Played: {self.total_games}")
        print(f"Your Total Wins: {self.user_score}")
        print(f"Computer Wins: {self.comp_score}")
        print(f"Draws: {self.draws}")
        print("Your Favorite Choice:")
        for name, count in self.choice_stats.items():
            print(f"  {name}: {count} times")
        rate = self.user_score / self.total_games * 100 \
            if self.total_games else 0
        print(f"Your Win Rate: {rate:.2f}%")

    def run(self):
        while True:
            print("\n--- MENU ---\n1. Show Rules\n"
                  "2. Play Match (Best of 5)\n3. View Analytics\n4. Exit")
            choice = read_int("Choice: ")
            if choice == 1:
                self.show_rules()
            elif choice == 2:
                self.play_match()
            elif choice == 3:
                self.show_analytics()
            elif choice == 4:
                print("Thanks for playing!")
                break
            else:
                print("Invalid!")


if __name__ == "__main__":
    RPSGame().run()
