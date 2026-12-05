import tkinter as tk
from tkinter import ttk

ENGLISH_WORDS = [
    "person", "name", "eye", "tongue", "hand", "blood", "water", "fire",
    "sun", "stone", "dog", "one", "two", "i", "you", "drink", "see",
    "die", "come", "child",
]

LANGUAGE_WORDS = {
    "Yoruba": ["ènìyàn", "orúkọ", "ojú", "ahọ́n", "ọwọ́", "ẹ̀jẹ̀", "omi", "iná", "òrùn", "òkúta", "ajá", "ọ̀kan", "méjì", "èmi", "ìwọ", "mu", "rí", "kú", "wá", "ọmọ"],
    "Igbo": ["mmadụ", "aha", "anya", "ire", "aka", "ọbara", "mmiri", "ọkụ", "anyanwụ", "nkume", "nkịta", "otu", "abụọ", "m", "gị", "ṅụọ", "hụ", "nwụọ", "bịa", "nwa"],
    "Idoma": ["ocE", "Le", "ikpweyi", "igbkE5i", "abo", "oi", "eNkpo", "Ola", "Eno", "Eco", "ewo", "ekpo", "Epa", "ami", "owo", "e5ogwa", "oma", "oekwu", "wa", "oyi"],
    "Hausa" ["muutum","suna","ido","harshe","hannu","jini","ruwa","wuta","rana","dutse","kare","daya","biyu","ni","kai","sha","gani","mutu","zo","yaro"},
}


DICTIONARY = {
    language: dict(zip(ENGLISH_WORDS, translations))
    for language, translations in LANGUAGE_WORDS.items()
}
LANGUAGES = list(DICTIONARY)


def translate(*_):
    word = word_var.get().strip().casefold()
    language = language_var.get()
    translation = DICTIONARY[language].get(word)
    if not word:
        result_var.set("Type an English word to translate.")
    elif translation:
        result_var.set(f"{word.title()} in {language}: {translation}")
    else:
        result_var.set(f"'{word}' is not available in the dictionary.")


root = tk.Tk()
root.title("Nigerian Languages Dictionary")
root.resizable(False, False)
frame = ttk.Frame(root, padding=100)
frame.grid()

ttk.Label(frame, text="Nigerian Languages Dictionary",
          font=("Segoe UI", 15, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 12))

ttk.Label(frame, text="Language:").grid(row=1, column=0, sticky="w", pady=4)
language_var = tk.StringVar(value=LANGUAGES[0])
menu = ttk.Combobox(frame, textvariable=language_var, values=LANGUAGES,
                    state="readonly", width=20)
menu.grid(row=1, column=1, pady=4)
menu.bind("<<ComboboxSelected>>", translate)


ttk.Label(frame, text="English word:").grid(row=2, column=0, sticky="w", pady=4)
word_var = tk.StringVar()


ttk.Entry(frame, textvariable=word_var, width=23).grid(row=2, column=1, pady=4)
result_var = tk.StringVar(value="Type an English word to translate.")
word_var.trace_add("write", translate)


ttk.Label(frame, textvariable=result_var, wraplength=340).grid(
    row=3, column=0, columnspan=2, sticky="w", pady=(12, 4))



root.mainloop()
