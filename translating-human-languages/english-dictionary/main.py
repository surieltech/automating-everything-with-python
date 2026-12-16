import json

file = open ('data.json')
data = json.load(file)

def define(word):
    word = word.lower()
    if word in data:
        return data[word]
    else:
        return "Word not found in the dictionary."

word = input("Enter a word to define: ")
definition = define(word)
#print(definition)
if definition:
    for item in definition:
        print(item)
else:
    print("No definition found.")