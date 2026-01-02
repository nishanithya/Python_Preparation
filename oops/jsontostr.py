# convert json data to python string
import json

with open("json1.json", "r") as f:
    data = json.load(f)

jsnstrng = json.dumps(data, indent=3)
print(jsnstrng)
