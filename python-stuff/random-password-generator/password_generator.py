import string
import secrets
import math
import subprocess
import sys

# Password Configuration
MAX_PASSWORD_LENGTH = 128

# ANSI terminal colors
RESET = "\033[0m"
RED = "\033[91m"
MAGENTA = "\033[95m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
CYAN = "\033[96m"
BOLD = "\033[1m"

# Password strength colors
STRENGTH_COLORS = {
    "Very Weak": RED,
    "Weak": MAGENTA,
    "Moderate": YELLOW,
    "Strong": GREEN,
    "Very Strong": BOLD + GREEN
}

# Color terminal text func
def color_text(text, color):
    if sys.stdout.isatty():
        return f"{color}{text}{RESET}"

    return text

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

# Transform multiple words func
def transform_words(words):
    transformed_words = []
    for word in words:
        transformed_words.append(transform_word(word))

    return transformed_words

# Insert string at random position func
def insert_at_random_position(base_string, inserted_string):
    position = secrets.randbelow(len(base_string) + 1)
    result = (base_string[:position] + inserted_string + base_string[position:])
    
    return result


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
    generated_uppercase = generate_random_characters(upper_alphabet, uppercase_count)
    generated_digit = generate_random_characters(digits, digit_count)
    generated_symbol = generate_random_characters(symbols, symbol_count)
    generated_lowercase = generate_random_characters(lower_alphabet, lowercase_count)

    # Put all together
    result = generated_uppercase + generated_digit + generated_symbol + generated_lowercase

    # Mutable and shuffle
    chars = list(result)
    secrets.SystemRandom().shuffle(chars)
    generated_password = "".join(chars)
    
    return generated_password

# Generate random characters func
def generate_random_characters(pool, count):
    return "".join(secrets.choice(pool) for _ in range (count))

# Calcuate estimated password entropy func
def calculate_entropy(password):
    pool_size = 0

    # Determine which character types are present
    if any(letter in lower_alphabet for letter in password):
        pool_size += len(lower_alphabet)

    if any(letter in upper_alphabet for letter in password):
        pool_size += len(upper_alphabet)

    if any(letter in digits for letter in password):
        pool_size += len(digits)

    if any(letter in symbols for letter in password):
        pool_size += len(symbols)

    # Prevent log2(0)
    if pool_size == 0:
        return 0

    # Calculate estimated entropy
    entropy = len(password) * math.log2(pool_size)

    return entropy


# Clarify password strength func
def classify_password_strength(entropy):
    if entropy >= 100:
        return "Very Strong"
    elif entropy >= 80:
        return "Strong"
    elif entropy >= 60:
        return "Moderate"
    elif entropy >= 40:
        return "Weak"
    else:
        return "Very Weak"


# Strengthen password func
def strengthen_password(password, additional_length):

    # Combine all character pools
    combined_pool = lower_alphabet + upper_alphabet + digits + symbols

    # Generate additional random characters
    additional_chars = generate_random_characters(combined_pool, additional_length)

    # Combine original password with additional characters
    strengthened_password = password + additional_chars

    return strengthened_password



# Random password mode func
def random_password_mode():

    password_length = get_valid_input(
        "Enter password length: ", 1, MAX_PASSWORD_LENGTH
    )

    uppercase_count, digit_count, symbol_count, lowercase_count = (
        get_password_constraints(password_length)
    )

    generated_password = generate_random_password(
        uppercase_count, digit_count, symbol_count, lowercase_count
    )

    # Store password generation settings
    settings = {
        "mode": "random",
        "password_length": password_length,
        "uppercase_count": uppercase_count,
        "digit_count": digit_count,
        "symbol_count": symbol_count,
        "lowercase_count": lowercase_count
    }

    return generated_password, settings


# Themed password mode func
def themed_password_mode():
    selected_theme = get_valid_theme()

    # Get word collection
    if selected_theme == "custom":
        theme_words = get_custom_theme()
    else:
        theme_words = themes[selected_theme]

    # Collect desired password length
    password_length = get_valid_input(
        "\nEnter password length: ", 2, MAX_PASSWORD_LENGTH)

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
        1, len(eligible_words))

    # Select themed words
    selected_words = select_theme_words(eligible_words, available_length, number_of_words)

    # Notify user if fewer words were selected
    if len(selected_words) < number_of_words:
        print(f"\nRequested up to {number_of_words} themed words.")
        print(
            f"Only {len(selected_words)} were selected "
            "before running out of fitting words.")

    # Transform selected words
    transformed_words = transform_words(selected_words)

    # Combine transformed words
    transformed_part = "".join(transformed_words)

    print(f"\nSelected words: {', '.join(selected_words)}")
    print(f"Transformed words: {', '.join(transformed_words)}")

    # Display character counts
    print("\nYour transformed words contain:")
    print(
        f"Uppercase letters: "
        f"{sum(letter.isupper() for letter in transformed_part)}"
    )

    print(
        f"Lowercase letters: "
        f"{sum(letter.islower() for letter in transformed_part)}"
    )

    print(
        f"Digits: "
        f"{sum(letter.isdigit() for letter in transformed_part)}"
    )

    print(
        f"Symbols: "
        f"{sum(letter in symbols for letter in transformed_part)}"
    )

    # Calculate remaining available characters
    remaining_length = password_length - len(transformed_part)
    print(f"\nRemaining characters: {remaining_length}")
    print("Enter constraints for additional characters:")

    uppercase_count, digit_count, symbol_count, lowercase_count = (
        get_password_constraints(remaining_length)
    )

    # Generate remaining random characters
    random_part = generate_random_password(uppercase_count, digit_count, symbol_count, lowercase_count)
    
    # Combine themed and random characters
    generated_password = insert_at_random_position(random_part, transformed_part)

    # Store themed password generation settings
    settings = {
        "mode": "themed",
        "password_length": password_length,
        "selected_words": selected_words,
        "uppercase_count": uppercase_count,
        "digit_count": digit_count,
        "symbol_count": symbol_count,
        "lowercase_count": lowercase_count
    }

    return generated_password, settings


# Display password results func
def display_password_results(password, label="Generated Password"):
    entropy = calculate_entropy(password)
    strength = classify_password_strength(entropy)
    colored_password = color_text(password, BOLD + CYAN)
    colored_strength = color_text(strength, STRENGTH_COLORS[strength])

    print(f"\n{label}: {colored_password}")
    print(f"Estimated Entropy: {entropy:.2f} bits")
    print(f"Estimated Strength: {colored_strength}")

# Regenerate password func
def regenerate_password(settings):
    # Generate random characters using stored constraints
    random_part = generate_random_password(
        settings["uppercase_count"],
        settings["digit_count"],
        settings["symbol_count"],
        settings["lowercase_count"]
    )

    # Random password mode
    if settings["mode"] == "random":
        generated_password = random_part

    # Themed password mode
    else:
        # Transform the original selected words again
        transformed_words = transform_words(settings["selected_words"])

        # Combine transformed words
        transformed_part = "".join(transformed_words)

        # Combine themed and random characters
        generated_password = insert_at_random_position(random_part, transformed_part)

    # Preserve strengthened password length
    additional_length = settings.get("additional_length", 0)

    if additional_length > 0:
        generated_password = strengthen_password(generated_password, additional_length)

    return generated_password


# Copy password to clipboard func
def copy_password(password):
    try:
        subprocess.run(
            ["pbcopy"],
            input=password,
            text=True,
            check=True
        )

        print("\nPassword copied to clipboard.")
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("\nUnable to copy password to clipboard.")


# Main program
def main():
    print("Welcome to the Password Generator!\n")
    
    # Main menu loop
    while True:
        user_choice = get_valid_input(
            "\nSelect password mode:\n"
            "1. Random password\n"
            "2. Themed password\n"
            "3. Exit\n\n"
            "Enter choice: ", 1, 3
        )

        # Exit program
        if user_choice == 3:
            print("\nThank you for using the Password Generator!")
            break

        # Random password mode
        elif user_choice == 1:
            generated_password, settings = random_password_mode()

        # Themed password mode
        else:
            generated_password, settings = themed_password_mode()

        # Track additional characters from strengthening
        settings["additional_length"] = 0

        # Display password results
        display_password_results(generated_password)

        # Password options loop
        while True:
            user_choice = get_valid_input(
                "\n1. Copy password to clipboard and return to main menu\n"
                "2. Strengthen password\n"
                "3. Regenerate password\n"
                "4. Exit program\n\n"
                "Enter choice: ", 1, 4
            )

            # Keep password
            if user_choice == 1:
                copy_password(generated_password)
                break

            # Strengthen password
            elif user_choice == 2:
                current_length = len(generated_password)

                # Check maximum password length
                if current_length >= MAX_PASSWORD_LENGTH:
                    print("\nMaximum password length reached.")
                    continue

                print(f"\nCurrent password length: {current_length}")

                new_length = get_valid_input(
                    "Enter new desired password length: ",
                    current_length + 1, MAX_PASSWORD_LENGTH)

                # Calculate additional characters needed
                additional_length = new_length - current_length

                # Strengthen password
                generated_password = strengthen_password(generated_password, additional_length)

                # Update stored strengthening information
                settings["additional_length"] += additional_length

                # Display updated results
                display_password_results(generated_password, "New Generated Password")

            # Regenerate password
            elif user_choice == 3:
                generated_password = regenerate_password(settings)
                display_password_results(generated_password, "Regenerated Password")

            # Exit entire program
            else:
                print("\nThank you for using the Password Generator!")
                return


if __name__ == "__main__":
    main()
