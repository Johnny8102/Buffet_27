import requests


# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer


choice = input("what pokemon would you like to learn about ")
a = "https://pokeapi.co/api/v2/pokemon/"+ choice
pokemon = requests.get(a).json()
print("name", end=" ")
print(pokemon["name"])
print("height", end=" ")
print(pokemon["height"])
print("weight", end=" ")
print(pokemon["weight"])
print("types", end=" ")
print(pokemon["types"][0]["type"]["name"])
print("abilities", end=" ")
print(pokemon["abilities"][0]["ability"]["name"])
print("base experience", end=" ")
print(pokemon["base_experience"])