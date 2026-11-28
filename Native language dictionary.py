words = {
    "water": "ruwa",
    "food": "abinci",
    "school": "makaranta",
    "woman": "mace",
    "drink": "sha",
    "life": "rayuwa",
    "world": "duniya",
    "hunger": "yunwa",
    "small": "ƙarami",
    "walk": "yi tafiya",
    "end": "ƙarshe",
    "learn": "koya",
    "today": "yau",
    "book": "littafi",
    "house": "gida",
    "rice": "shinkafa",
    "fish": "kifi",
    "road": "hanya",
    "dog": "kare",
    "eat": "ci",
}

print("Choose an English word:")
for number, word in enumerate(words, start=1):
    print(f"{number}. {word}")

while True:
    choice = input("\nType a number (or q to quit): ")

    if choice.lower() == "q":
        print("Goodbye!")
        break
    elif choice.isdigit() and 1 <= int(choice) <= len(words):
        english = list(words)[int(choice) - 1]
        print(f"English: {english}")
        print(f"Hausa: {words[english]}")
    else:
        print("Please choose a number from 1 to 20.")
