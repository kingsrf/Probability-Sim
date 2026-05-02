from coin_toss import simulate_coin_tosses
from die_roll import simulate_die_rolls
from card_draw import simulate_card_draws
from compound_events import simulate_compound_events


def display_menu():
    print("\n=== Probability Experiment Simulator ===")
    print("1. Simulate Coin Tosses")
    print("2. Roll a Die")
    print("3. Draw Cards")
    print("4. Probability of Compound Events")
    print("5. Exit")


def main():
    while True:
        display_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            simulate_coin_tosses()
        elif choice == "2":
            simulate_die_rolls()
        elif choice == "3":
            simulate_card_draws()
        elif choice == "4":
            simulate_compound_events()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 through 5.")


if __name__ == "__main__":
    main()
