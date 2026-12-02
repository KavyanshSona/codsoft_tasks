"""Advanced Scientific Calculator - CodSoft Python Internship Project."""
import math

HISTORY_FILE = "calc_history.txt"


def fmt(x):
    """Formats a number without unnecessary trailing zeros."""
    return f"{x:g}"


class Calculator:
    def __init__(self):
        self.history = []
        print("\n" + "=" * 42)
        print("  ADVANCED SCIENTIFIC CALCULATOR v2.0")
        print("  Developed for CODSOFT PYTHON INTERNSHIP")
        print("=" * 42)

    def save_history(self, record):
        self.history.append(record)
        with open(HISTORY_FILE, "a") as f:
            f.write(record + "\n")

    @staticmethod
    def get_number(prompt):
        """Keeps asking until the user enters a valid number."""
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid input! Please enter a number.")

    # ---------------- operations ----------------
    def add(self, a, b):
        print("Result:", fmt(a + b))
        self.save_history(f"{fmt(a)} + {fmt(b)} = {fmt(a + b)}")

    def subtract(self, a, b):
        print("Result:", fmt(a - b))
        self.save_history(f"{fmt(a)} - {fmt(b)} = {fmt(a - b)}")

    def multiply(self, a, b):
        print("Result:", fmt(a * b))
        self.save_history(f"{fmt(a)} * {fmt(b)} = {fmt(a * b)}")

    def divide(self, a, b):
        if b == 0:
            print("Error: Division by zero not allowed!")
            return
        print(f"Result: {a / b:.4f}")
        self.save_history(f"{fmt(a)} / {fmt(b)} = {a / b:.4f}")

    def power(self, a, b):
        try:
            result = math.pow(a, b)
        except (ValueError, OverflowError):
            print("Error: Invalid power operation!")
            return
        print("Result:", fmt(result))
        self.save_history(f"{fmt(a)} ^ {fmt(b)} = {fmt(result)}")

    def square_root(self, a):
        if a < 0:
            print("Error: Negative number!")
            return
        print("Result:", fmt(math.sqrt(a)))
        self.save_history(f"sqrt({fmt(a)}) = {fmt(math.sqrt(a))}")

    def logarithm(self, a):
        if a <= 0:
            print("Error: Log of non-positive!")
            return
        print("Log:", fmt(math.log10(a)))
        self.save_history(f"log({fmt(a)}) = {fmt(math.log10(a))}")

    def show_history(self):
        print("\n--- CALCULATION HISTORY ---")
        try:
            with open(HISTORY_FILE) as f:
                lines = f.read().splitlines()
        except FileNotFoundError:
            lines = []
        if not lines:
            print("No history found.")
        for i, line in enumerate(lines, start=1):
            print(f"{i}. {line}")

    def clear_history(self):
        open(HISTORY_FILE, "w").close()
        self.history.clear()
        print("History cleared successfully!")

    def run(self):
        while True:
            print("\n--- MAIN MENU ---")
            print("1. Addition (+)\n2. Subtraction (-)\n"
                  "3. Multiplication (*)\n4. Division (/)")
            print("5. Power (x^y)\n6. Square Root\n7. Logarithm (log10)")
            print("8. View History\n9. Clear History\n10. Exit")
            try:
                choice = int(input("Enter choice: "))
            except ValueError:
                print("Invalid choice!")
                continue

            if 1 <= choice <= 5:
                a = self.get_number("Enter first number: ")
                b = self.get_number("Enter second number: ")
                operations = {1: self.add, 2: self.subtract,
                              3: self.multiply, 4: self.divide,
                              5: self.power}
                operations[choice](a, b)
            elif choice in (6, 7):
                a = self.get_number("Enter number: ")
                if choice == 6:
                    self.square_root(a)
                else:
                    self.logarithm(a)
            elif choice == 8:
                self.show_history()
            elif choice == 9:
                self.clear_history()
            elif choice == 10:
                print("Thank you! Exiting calculator.")
                break
            else:
                print("Invalid choice!")


if __name__ == "__main__":
    Calculator().run()
