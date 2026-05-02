import random
import matplotlib.pyplot as plt
from collections import Counter


def simulate_die_rolls():
    rolls = [random.randint(1, 6) for _ in range(60)]
    counts = Counter(rolls)

    print("\n=== Task 2: Rolling a Die ===")
    for face in range(1, 7):
        print(f"{face}: {counts[face]}")

    faces = list(range(1, 7))
    frequencies = [counts[face] for face in faces]

    plt.figure(figsize=(6, 4))
    plt.bar(faces, frequencies)
    plt.title("Die Roll Distribution (60 Rolls)")
    plt.xlabel("Die Face")
    plt.ylabel("Frequency")
    plt.xticks(faces)
    plt.tight_layout()
    plt.show()