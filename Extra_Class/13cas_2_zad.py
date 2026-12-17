import pathlib
file = pathlib.Path("text_files/duck.txt")
try:
    content = file.read_text(encoding = "utf-8")
except FileNotFoundError:
    print("File not found")
else:
    words = content.split()
    num_words = len(words)
    print(f"The file{file} has about {num_words} words")