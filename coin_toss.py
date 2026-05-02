import random
import matplotlib.pyplot as plt
from collections import Counter


def simulate_coin_tosses():
    tosses = [random.choice(["Heads", "Tails"]) for _ in range(100)]
    counts = Counter(tosses)

    print("\n=== Task 1: Simulating Coin Tosses ===")
    print(f"Heads: {counts['Heads']}")
    print(f"Tails: {counts['Tails']}")

    plt.figure(figsize=(6, 4))
    plt.bar(counts.keys(), counts.values())
    plt.title("Coin Toss Results (100 Tosses)")
    plt.xlabel("Outcome")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()