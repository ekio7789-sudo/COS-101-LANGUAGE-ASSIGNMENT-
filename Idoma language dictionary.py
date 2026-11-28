
english_to_idoma = {
    "good morning": "Nma ochi",
    "how are you": "Agbehii",
    "i am alright": "Mgbehi",
    "good afternoon": "Nma eno",
    "how is the day": "Iche be",
    "good evening": "Nma one",
    "good night": "Nmo gb'ochi",
    "welcome": "Ahinya o'wa",
    "thank you": "Ahinya",
    "safe journey": "Owe ko gbu o",
    "one": "Eye",
    "two": "Epa",
    "three": "Eta",
    "four": "Ene",
    "five": "Elo",
    "six": "Eli",
    "seven": "Ahapa",
    "eight": "Ahata",
    "nine": "Ahane",
    "ten": "Igwo"
}

print("================================")
print(" ENGLISH TO IDOMA DICTIONARY")
print("================================")

while True:
    word = input("\nEnter an English word (or type exit): ").lower().strip()

    if word == "exit":
        print("Thank you for using English to Idoma Dictionary!")
        break

    if word in english_to_idoma:
        print("Idoma Translation:", english_to_idoma[word])

    else:
        print("Sorry, word not found in the dictionary.")
