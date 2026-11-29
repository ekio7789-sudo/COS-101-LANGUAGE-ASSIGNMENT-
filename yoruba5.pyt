# Yoruba to English Translator
# Simple dictionary-based translation

yoruba_dictionary = {
    "mo": "I",
    "o": "you",
    "emi": "me",
    "awa": "we",
    "won": "they",
    "omo": "child",
    "ile": "house",
    "omi": "water",
    "ounje": "food",
    "baba": "father",
    "iya": "mother",
    "ore": "friend",
    "ife": "love",
    "bawo": "how",
    "dara": "good",
    "je": "eat",
    "lo": "go",
    "wa": "come",
    "dupe": "thank you",
    "rara": "no"
}

def translate_yoruba(text):
    words = text.lower().split()
    translated_words = []

    for word in words:
        translated_words.append(
            yoruba_dictionary.get(word, word)
        )

    return " ".join(translated_words)


print("Yoruba to English Translator")
print("Type 'exit' to close the program.")

while True:
    sentence = input("\nEnter Yoruba: ")

    if sentence.lower() == "exit":
        print("Goodbye!")
        break

    translation = translate_yoruba(sentence)

    print("English:", translation)
