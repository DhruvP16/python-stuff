import string
import secrets

# Pool for lower-case letters using .ascii_lowercas
lower_alphabet = string.ascii_lowercase


print("Welcome to the Password Generator!\n");

password_length = int(input("Enter password length: "));

# Select random letter from pool in range of length and becomes password
generated_password = "".join(secrets.choice(lower_alphabet) for letter in range(password_length))


print(f"Generated Password: {generated_password}");
