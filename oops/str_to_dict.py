# convert JSON string to python dict
import json
data = '{"name":"Nithiya","age":11,"skills":["Java","Python","postgres"]}'  # JSON string
pydict = json.loads(data)
print(pydict)
print(type(pydict))   # to show it's a python dict
