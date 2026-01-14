book = {}
book['prashanth'] = {
    "name" : "sri",
    "rank" : "1"
}

book['soumya'] = {
    "name" : "sresh",
    "rank" : "2"
}

import json 

json.dumps(book)
print(book)

s = book["soumya"]["name"]
print(s)
print(type(s))

w = json.dumps(book)
with open("C:/Users/B004946/OneDrive - Macy's, Inc/Desktop/Python_Practice/prashanth.txt", "w") as f:
    f.write(w)

with open("C:/Users/B004946/OneDrive - Macy's, Inc/Desktop/Python_Practice/prashanth.txt", "r") as r:
    k = r.read()
    print(k)
    print(type(k)) # This is string but not dictionary


p = json.loads(k)
print(p)
print(type(p))