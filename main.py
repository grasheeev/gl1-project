import random
import string

char = ""

while char != "w":
    char = random.choice(string.ascii_letters)

    print(f"La lettre est {char}")
