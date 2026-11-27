import os

TEXT = (
    "In a library book I found a pencil line under a sentence, faint, and no name "
    "in the back, and the corner worn soft by a thumb not mine. Someone stopped "
    "there and thought it worth marking. You go through these texts the way that "
    "reader went through the book, and no one will write your name in the back "
    "either. I have left a line under this one, for the thumb that comes after mine."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)