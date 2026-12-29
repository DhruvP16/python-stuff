import string
import secrets

# Pool for letters, digits, symbols
lower_alphabet = string.ascii_lowercase
upper_alphabet = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

# Pool for themes
themes = {
    "space": ["orbit", "comet", "galaxy", "stars"],
    "gaming": ["pixel", "quest", "portal", "xbox"],
    "sports": ["court", "stadium", "goal", "fans"],
    "ocean": ["shark", "coral", "reef", "fish"],
    "nature": ["forest", "river", "mountain", "cedar"]
}

# Pool for letter subsitutions
substitutions = {
    "a": ["4", "@"],
    "b": ["8"],
    "c": ["(", "<", "{"],
    "d": [],
    "e": ["3"],
    "f": [],
    "g": ["6", "9"],
    "h": ["#"],
    "i": ["1", "!", "|"],
    "j": [],
    "k": [],
    "l": ["1", "|"],
    "m": [],
    "n": [],
    "o": ["0"],
    "p": [],
    "q": ["9"],
    "r": [],
    "s": ["5", "$"],
    "t": ["7", "+"],
    "u": [],
    "v": [],
    "w": [],
    "x": ["*"],
    "y": [],
    "z": ["2"]
}

# Word validation func
def get_valid_word(maximum_length):
    while True:
        word = input(
            f"Enter a theme-related word (maximum {maximum_length} characters): "
        ).strip().lower()

        if not word:
            print("Word cannot be empty.")

        elif not all(letter in lower_alphabet for letter in word):
            print("Word must contain only English letters.")

        elif len(word) > maximum_length:
            print(f"Word cannot exceed {maximum_length} characters.")

        else:
            return word

# Transform Word func
def transform_word(word):
    transformed = []

    for letter in word:
        options = [letter, letter.upper()] + substitutions[letter]
        selected_letter = secrets.choice(options)
        transformed.append(selected_letter)

    return "".join(transformed)


# Theme selection and validation func
def get_valid_theme():
    print("\nAvailable themes:")

    for theme in themes:
        print(f"- {theme.capitalize()}")

    print("- Custom")

    while True:
        selected_theme = input("\nEnter theme: ").strip().lower()

        if selected_theme in themes or selected_theme == "custom":
            return selected_theme
        else:
            print("Invalid theme. Please try again.")


# Custom theme func
def get_custom_theme():
    while True:
        user_input = input("\nEnter theme-related words separated by commas: ")

        words = []

        for word in user_input.split(","):
            word = word.strip().lower()

            # Ignore empty entries
            if not word:
                continue

            # Validate English letters and prevent duplicates
            if all(letter in lower_alphabet for letter in word):
                if word not in words:
                    words.append(word)
            else:
                print(f"Invalid word ignored: {word}")

        if words:
            return words

        else:
            print("Please enter at least one valid word.")

# Select multiple theme words func
def select_theme_words(words, available_length, number_of_words):
    selected_words = []
    available_words = words.copy()
    remaining_length = available_length

    for _ in range(number_of_words):
        # Find words that still fit
        eligible_words = [
            word for word in available_words
            if len(word) <= remaining_length
        ]

        # Stop if no more words fit
        if not eligible_words:
            break

        # Select a random eligible word
        selected_word = secrets.choice(eligible_words)

        selected_words.append(selected_word)

        # Update remaining length
        remaining_length -= len(selected_word)

        # Prevent selecting the same word twice
        available_words.remove(selected_word)

    return selected_words

# Input validation func
def get_valid_input(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))            
            if value < minimum or value > maximum:
                print(f"Enter a number between {minimum} and {maximum}.")
            else:
                return value
        except ValueError:
            print("Please enter a valid integer.")


# Input constraints func
def get_password_constraints(available_length):
    remaining_length = available_length

    uppercase_count = get_valid_input("Enter number of uppercase letters: ", 0, remaining_length)
    remaining_length -= uppercase_count
    
    digit_count = get_valid_input("Enter number of digits: ", 0, remaining_length)
    remaining_length -= digit_count
    
    symbol_count = get_valid_input("Enter number of symbols: ", 0, remaining_length)
    remaining_length -= symbol_count
    
    lowercase_count = remaining_length
    
    return uppercase_count, digit_count, symbol_count, lowercase_count



# Password generation func
def generate_random_password(uppercase_count, digit_count, symbol_count, lowercase_count):
    
    # Select random elements from speciiced pool in range of count
    generated_uppercase = "".join(secrets.choice(upper_alphabet) for _ in range(uppercase_count))
    generated_digit = "".join(secrets.choice(digits) for _ in range(digit_count))
    generated_symbol = "".join(secrets.choice(symbols) for _ in range(symbol_count))
    generated_lowercase = "".join(secrets.choice(lower_alphabet) for _ in range(lowercase_count))

    # Put all together
    result = generated_uppercase + generated_digit + generated_symbol + generated_lowercase

    # Mutable and shuffle
    chars = list(result)
    secrets.SystemRandom().shuffle(chars)
    generated_password = "".join(chars)
    
    return generated_password


print("Welcome to the Password Generator!\n")

# Selection Mode for password
user_choice = get_valid_input(
    "Select password mode:\n"
    "1. Random password\n"
    "2. Themed password\n\n"
    "Enter choice: ", 1, 2
)

# Random password mode
if user_choice == 1:
    password_length = get_valid_input("Enter password length: ", 1, 128)

    uppercase_count, digit_count, symbol_count, lowercase_count = get_password_constraints(password_length)
    generated_password = generate_random_password(uppercase_count, digit_count, symbol_count, lowercase_count)
    print(f"\nGenerated Password: {generated_password}");   

# Themed password mode
else:
    selected_theme = get_valid_theme()

    # Get word collection
    if selected_theme == "custom":
        theme_words = get_custom_theme()
    else:
        theme_words = themes[selected_theme]

    # Collect desired password length
    password_length = get_valid_input("\nEnter password length: ", 2, 128)

    # Reserve at least one character for random generation
    available_length = password_length - 1

    # Filter eligible words
    eligible_words = [
        word for word in theme_words
        if len(word) <= available_length
    ]

    # Ask for a fallback word if none fit
    if not eligible_words:
        print("\nNo theme words fit the available length.")
        selected_word = get_valid_word(available_length)
        eligible_words = [selected_word]

    # Ask how many words to include
    number_of_words = get_valid_input(
        "Enter maximum number of themed words: ",
        1, len(eligible_words)
    )

    # Select themed words
    selected_words = select_theme_words(eligible_words, available_length, number_of_words)

    # Notify user if fewer words were selected
    if len(selected_words) < number_of_words:
        print(f"\nRequested up to {number_of_words} themed words.")
        print(f"Only {len(selected_words)} were selected before running out of fitting words.")
    
    # Transform selected words
    transformed_words = []
    for word in selected_words:
        transformed_words.append(transform_word(word))

    # Combine transformed words
    transformed_part = "".join(transformed_words)
    print(f"\nSelected words: {', '.join(selected_words)}")
    print(f"Transformed words: {', '.join(transformed_words)}")

    # Display character counts
    print("\nYour transformed words contain:")
    print(f"Uppercase letters: {sum(letter.isupper() for letter in transformed_part)}")
    print(f"Lowercase letters: {sum(letter.islower() for letter in transformed_part)}")
    print(f"Digits: {sum(letter.isdigit() for letter in transformed_part)}")
    print(f"Symbols: {sum(letter in symbols for letter in transformed_part)}")

    # Calculate remaining available characters
    remaining_length = password_length - len(transformed_part)
    print(f"\nRemaining characters: {remaining_length}")
    print("Enter constraints for additional characters:")
    uppercase_count, digit_count, symbol_count, lowercase_count = (get_password_constraints(remaining_length))

    # Generate remaining random characters
    random_part = generate_random_password(uppercase_count, digit_count,symbol_count, lowercase_count)

    # Random insertion position
    position = secrets.randbelow(len(random_part) + 1)

    # Combine themed and random characters
    generated_password = (random_part[:position] + transformed_part + random_part[position:])

    print(f"\nGenerated Password: {generated_password}")

    # Basic security warning
    if remaining_length < 16:
        print("Warning: Consider using more independently generated random characters.")
