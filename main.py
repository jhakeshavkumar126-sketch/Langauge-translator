# Language Translator - English to Hindi

translations = {
    "hello": "Namaste",
    "thank you": "Dhanyavaad",
    "good morning": "Suprabhat",
    "good night": "Shubh Ratri",
    "how are you": "Aap kaise hain",
    "i am fine": "Main theek hoon",
    "yes": "Haan",
    "no": "Nahi",
    "please": "Kripya",
    "sorry": "Maaf kijiye",
    "friend": "Dost",
    "family": "Parivaar",
    "water": "Paani",
    "food": "Khaana",
    "home": "Ghar",
    "school": "Vidyalaya",
    "love": "Pyaar",
    "happy": "Khush",
    "new year": "Naya Saal",
    "happy new year": "Naye Saal ki Shubhkamnayein"
}

def translate(text):
    text = text.lower().strip()
    if not text:
        return "Error: Please enter some text."
    return translations.get(text, "Sorry, translation not found.")

if __name__ == "__main__":
    print("=== Language Translator (English to Hindi) ===")
    print("Type 'exit' to stop\n")

    while True:
        user_input = input("Enter English word/sentence: ")
        if user_input.lower() == "exit":
            print("Goodbye!")
            break
        print("Hindi:", translate(user_input))
        print()
