import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
print(data[0])

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
def print_pokemon_names(pokedex_data):
    for pokemon in pokedex_data:
        print(pokemon["name"]["english"])

print_pokemon_names(data)


# Add a language choice feature and print the pokemons name based on the user input
def print_names_language(pokedex_data):
    lang = input("Choose a language (english, japanese, chinese, french)").lower()
    for pokemon in pokedex_data:
        if lang == "english":
                print(pokemon["name"]["english"])
        elif lang == "japanese":
                print(pokemon["name"]["japanese"])
        elif lang == "chinese":
                print(pokemon["name"]["chinese"])
        elif lang == "french":
                print(pokemon["name"]["french"])
        else:
                print("Language not found.")
                break
print_names_language(data)


# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user
def find_by_type(pokedex_data):
    search_type = input("enter pokemon type (e.g., fire, water, grass)").capitalize()
    found_pokemon = []
    
    for pokemon in pokedex_data:
        if search_type in pokemon["type"]:
            found_pokemon.append(pokemon["name"]["english"])
            
    if len(found_pokemon) == 0:
        print("no pokemon found of that type")
    else:
        print(found_pokemon)

find_by_type(data)


#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
def find_by_name(pokedex_data):
    search_name = input("What pokemon?").lower()
    searches = []

    for pokemon in pokedex_data:
        if search_name in pokemon["name"]["english"].lower():
            searches.append(pokemon["name"]["english"])

    if len(searches) == 0:
        print("no pokemon found with that name")
    else:
        print(searches)
 
find_by_name(data)


#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
pokemove = open("./moves.json", encoding="utf8")
moves_data = json.load(pokemove)

def poke_moves(pokedex_data):
    search_name = input("What pokemon?").lower()
    pokemon_types = []

    for pokemon in pokedex_data:
         if pokemon["name"]["english"].lower() == search_name:
            pokemon_types = pokemon["type"]

    learnable_moves = []
    for move in moves_data:
        if move["type"] in pokemon_types:
            learnable_moves.append(move["ename"])
    print(learnable_moves)
poke_moves(data)