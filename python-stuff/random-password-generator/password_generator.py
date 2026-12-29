import string
import secrets

# Pool for letters, digits, symbols
lower_alphabet = string.ascii_lowercase
upper_alphabet = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation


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


print("Welcome to the Password Generator!\n")


# Input constraints
password_length = get_valid_input("Enter password length: ", 1, 128)
remaining_length = password_length

uppercase_count = get_valid_input("Enter number of uppercase letters: ", 0, remaining_length)
remaining_length -= uppercase_count

digit_count = get_valid_input("Enter number of digits: ", 0, remaining_length)
remaining_length -= digit_count

symbol_count = get_valid_input("Enter number of symbols: ", 0, remaining_length)
remaining_length -= symbol_count

lowercase_count = remaining_length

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

print(f"Generated Password: {generated_password}");
