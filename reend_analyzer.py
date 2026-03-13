from collections import Counter
import matplotlib.pyplot as plt
from data_manager import load_posts


def trending_words():

    posts = load_posts()

    if not posts:
        print("No posts available.")
        return

    words = []

    for post in posts:

        clean_words = post.lower().split()

        words.extend(clean_words)

    common = Counter(words).most_common(10)

    print("\nTop Trending Words")

    for word, count in common:
        print(word, ":", count)

    labels = [w for w, c in common]
    values = [c for w, c in common]

    plt.bar(labels, values)
    plt.title("Trending Topics")
    plt.xlabel("Words")
    plt.ylabel("Frequency")
    plt.show()