# Random Password Generator

## Overview

This is a password generator that I made as part of my Python mini projects. The idea was to create a password generator that not only generates random passwords but also allows the user to generate passwords based on themes, making them somewhat easier to remember.

Users can choose their own password length, character constraints, themes, and even provide their own words. I also added password strength estimation, strengthening, and regeneration so users have more control over the password they generate.

## Features

### Random Password Mode

- Choose the password length.
- Choose the number of uppercase letters, digits, and symbols.
- Automatically fill the remaining characters with lowercase letters.
- Randomly generate and shuffle the characters.

### Themed Password Mode

- Choose from predefined themes: Space, Gaming, Sports, Ocean, and Nature.
- Create a custom theme by entering your own words.
- Choose how many themed words to include.
- Randomly transform letters into uppercase letters, digits, or symbols.
- Fill the remaining password length with random characters.
- Insert the transformed words at a random position within the password.

### Other Features

- Estimated password entropy and strength.
- Strengthen a password by adding more random characters.
- Regenerate a password without entering the same settings again.
- Copy the generated password to the clipboard on macOS.
- Color-coded password and strength output.
- Input validation and interactive menus.

## How to Run

Python 3 is required to run the program. No external packages need to be installed.

Navigate to the project folder:

```bash
cd random-password-generator
```

Run the program:

```bash
python3 password_generator.py
```

The program will display the following menu:

```text
Select password mode:
1. Random password
2. Themed password
3. Exit
```

After generating a password, the user can copy it, strengthen it, regenerate it, return to the main menu, or exit the program.

## Password Strength and Entropy

I added entropy calculation as a way to give the user an idea of how strong their generated password might be.

The formula used is:

```text
Entropy = Password Length × log2(Character Pool Size)
```

The character pool size is calculated based on whether the generated password contains lowercase letters, uppercase letters, digits, and symbols.

| Estimated Entropy | Estimated Strength |
|---|---|
| Below 40 bits | Very Weak |
| 40 to below 60 bits | Weak |
| 60 to below 80 bits | Moderate |
| 80 to below 100 bits | Strong |
| 100 bits and above | Very Strong |

This is only an estimate and does not guarantee that a password is secure.

## Project Structure

```text
random-password-generator/
├── password_generator.py
├── test_unit.py
├── test_integration.py
├── .gitignore
└── README.md
```

## Testing

I used both unit testing and integration testing to test the functionality of the password generator.

Unit testing was used to test individual functions, while integration testing was used to test the program as a whole by automatically providing user inputs and checking the output.

There are a total of 34 automated tests:

- 21 unit tests
- 13 integration tests

Some of the things tested include password length, character constraints, word transformations, entropy calculations, strengthening, regeneration, and menu navigation.

### Run Unit Tests

```bash
python3 -m unittest test_unit.py -v
```

### Run Integration Tests

```bash
python3 -m unittest test_integration.py -v
```

### Run All Tests

```bash
python3 -m unittest test_unit test_integration -v
```

## What I Learned

The main purpose of this project was to get more comfortable with Python and learn new concepts while making something that could be useful.

Some of the concepts I worked with include:

- Dictionaries and lists
- Functions and returning multiple values
- List comprehensions and generator expressions
- Exception handling and input validation
- String manipulation and slicing
- Nested loops
- Secure random generation using the `secrets` module
- Refactoring and reducing repeated code
- Unit testing and integration testing
- Using `subprocess` to run other programs
- Adding colors to terminal output

This was also my first time using Python's `unittest` module to create automated tests for a project.

## Design Decisions, Limitations, and Thoughts

### Themed Password Constraints

Originally, I wanted the user to enter all their password constraints before generating the themed portion of the password. However, I realized that some words could not be transformed to fit certain constraints, especially if the user wanted a large number of digits or symbols.

Instead of trying to force a word to match the constraints, I changed the process so the user selects a theme and password length first. The program then selects and transforms the words before asking for the remaining character constraints. This gives the user more flexibility and makes the generation process simpler.

### Multiple Themed Words

I originally planned to only include one themed word in a password, but I decided to allow multiple words because it could make passwords easier to remember.

The user chooses the maximum number of words they want to include, but the program may select fewer depending on how much space is available. Since the words are selected randomly, it is possible that a different combination of words could have fit better.

### Password Length

I set the maximum password length to 128 characters. This is not a restriction of Python, but something I decided to include to prevent unnecessarily large password lengths.

I also decided not to enforce a high minimum password length because I wanted the user to have control over the length. In themed mode, at least one character is reserved for random generation. However, this does not mean the resulting password is necessarily strong.

### Password Entropy

One thing I thought about was whether to calculate entropy using only the randomly generated characters in a themed password or using the entire generated password.

I decided to use the entire password to keep the calculation consistent between both password modes. However, this is a simplified estimate and can overestimate the strength of themed passwords because recognizable words and common substitutions can be easier to guess.

A possible improvement would be to account for how much randomness was introduced during each part of the generation process.

### Password Regeneration

When regenerating a themed password, the program uses the same original selected words but transforms them again and generates new random characters. I decided to do this so the original word lengths and character constraints could be maintained without asking the user to enter their settings again.

If the user strengthened the password, the additional length is also preserved when regenerating it.

### Password Storage

I considered adding a way to permanently save generated passwords, but I decided not to store passwords in a local text file because of security concerns. Instead, the program allows the user to copy the password to their clipboard.

Permanent encrypted password storage would be an interesting feature to explore in a separate password manager project.

### Platform Limitations

Most of the program should work on different operating systems since it uses Python's built-in modules. However, the clipboard feature currently uses the macOS `pbcopy` command because I developed and tested the application on a Mac. The clipboard functionality could be expanded to support Windows and Linux in the future.
