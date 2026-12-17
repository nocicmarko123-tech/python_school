import pathlib
import json
name = input()
file = pathlib.Path("username.json")
contents = json.dumps(name)
file.write_text(contents)
print("One")