import yaml

data = {
    "name": "Nagaraj",
    "age": 20,
    "games": ["cricket", "basketball", "football"]
}

# Writing to YAML file
with open("game.yml", "w") as f:
    yaml.dump(data, f)

# Reading from YAML file
with open("game.yml", "r") as f:
    ymldata = yaml.safe_load(f)

print(ymldata["name"])
