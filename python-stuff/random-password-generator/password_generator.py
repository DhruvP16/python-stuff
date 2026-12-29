import string
import secrets

# Pool for letters, digits, symbols
lower_alphabet = string.ascii_lowercase
upper_alphabet = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation


print("Welcome to the Password Generator!\n");


# Input constraints
password_length = int(input("Enter password length: "))
uppercase_count = int(input("Enter number of uppercase letters: "))
digit_count = int(input("Enter number of digits: "))
symbol_count = int(input("Enter number of symbols: "))
lowercase_count = password_length - uppercase_count - digit_count - symbol_count

# Select random elements from specificed pool in range of count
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
