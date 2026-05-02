import random
import matplotlib.pyplot as plt
from collections import Counter


def simulate_compound_events():
    both_heads = 0
    at_least_one_head = 0
    outcomes = Counter()

    for _ in range(50):
        flip1 = random.choice(["H", "T"])
        flip2 = random.choice(["H", "T"])
        outcome = flip1 + flip2
        outcomes[outcome] += 1

        if outcome == "HH":
            both_heads += 1

        if "H" in outcome:
            at_least_one_head += 1

    print("\n=== Task 4: Probability of Compound Events ===")
    print("Outcome counts:")
    for outcome in ["HH", "HT", "TH", "TT"]:
        print(f"{outcome}: {outcomes[outcome]}")

    print(f"\nBoth heads: {both_heads}")
    print(f"At least one head: {at_least_one_head}")

    plt.figure(figsize=(6, 4))
    plt.bar(["Both Heads", "At Least One Head"], [both_heads, at_least_one_head])
    plt.title("Compound Coin Events (50 Trials)")
    plt.xlabel("Event")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()
    