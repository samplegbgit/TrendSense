from data_manager import add_post
from sentiment import analyze_sentiment
from trend_analyzer import trending_words


while True:

    print("\nTrendSense")
    print("1 Add Post")
    print("2 Analyze Sentiment")
    print("3 Show Trending Topics")
    print("4 Exit")

    choice = input("Choose option: ")

    if choice == "1":

        text = input("Enter post text: ")
        add_post(text)

        print("Post added successfully!")

    elif choice == "2":

        analyze_sentiment()

    elif choice == "3":

        trending_words()

    elif choice == "4":

        print("Exiting program.")
        break