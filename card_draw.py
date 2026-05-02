import random
import matplotlib.pyplot as plt


def create_deck():
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    return [f"{rank} of {suit}" for suit in suits for rank in ranks]


def simulate_card_draws():
    deck = create_deck()
    random.shuffle(deck)
    draws = deck[:20]

    red_count = 0
    black_count = 0

    for card in draws:
        if "Hearts" in card or "Diamonds" in card:
            red_count += 1
        else:
            black_count += 1

    print("\n=== Task 3: Drawing Cards ===")
    print(f"Red cards: {red_count}")
    print(f"Black cards: {black_count}")

    plt.figure(figsize=(6, 4))
    plt.bar(["Red", "Black"], [red_count, black_count])
    plt.title("Red vs Black Cards (20 Draws)")
    plt.xlabel("Card Color")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()