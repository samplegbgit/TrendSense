FILE = "posts.txt"

def add_post(text):

    with open(FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def load_posts():

    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return f.readlines()
    except:
        return []