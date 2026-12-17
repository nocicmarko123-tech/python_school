#API,JSON, import json, .dumps() - writing, .loads(),
import pathlib
import json

file = pathlib.Path("numbers.json")
contects = file.read_text()
numbers = json.loads(contects)

print(numbers)