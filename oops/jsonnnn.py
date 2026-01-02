import json

data = {"name": "Nithiya", "age": 21, "skills": ["Java", "Python"]}
with open("json1.json", "w") as f:
    json.dump(data, f, indent=8)
with open("json1.json", "r") as f:
    val = json.load(f)#json.load() → reads JSON file and converts it back to a Python dictionary

print(val)


# json.dump() → saves the data into the file in JSON format

# indent=8 → makes the output look neat and formatted