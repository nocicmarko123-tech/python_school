import pathlib
import json

file = pathlib.Path("username.json")
contents = file.read_text()
content = json.loads(contents)
print(f"Welcome {content}!")
