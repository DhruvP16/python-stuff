import unittest
import string
import math

from password_generator import (
    generate_random_characters,
    generate_random_password,
    transform_word,
    transform_words,
    substitutions,
    select_theme_words,
    insert_at_random_position,
    calculate_entropy,
    classify_password_strength,
    strengthen_password,
    regenerate_password
)


class TestPasswordGenerator(unittest.TestCase):

    # Test 1 - Random character length
    def test_random_character_length(self):

        result = generate_random_characters(string.ascii_lowercase, 10)

        self.assertEqual(len(result), 10)

    # Test 2 - Random character pool
    def test_random_character_pool(self):

        result = generate_random_characters(string.digits, 10)

        self.assertTrue(
            all(character in string.digits for character in result)
        )

    # Test 3 - Zero random characters
    def test_zero_characters(self):

        result = generate_random_characters(string.ascii_lowercase, 0)

        self.assertEqual(result, "")

    # Test 4 - Random password length
    def test_random_password_length(self):

        result = generate_random_password(3, 4, 2, 7)

        self.assertEqual(len(result), 16)

    # Test 5 - Random password character counts
    def test_random_password_constraints(self):

        result = generate_random_password(3, 4, 2, 7)

        self.assertEqual(sum(c.isupper() for c in result), 3)

        self.assertEqual(sum(c.isdigit() for c in result), 4)

        self.assertEqual(sum(c in string.punctuation for c in result), 2)

        self.assertEqual(sum(c.islower() for c in result), 7)

    # Test 6 - Word transformation length
    def test_transform_word_length(self):

        result = transform_word("galaxy")

        self.assertEqual(len(result), 6)

    # Test 7 - Valid letter substitutions
    def test_valid_substitutions(self):

        word = "galaxy"

        result = transform_word(word)

        for original, transformed in zip(word, result):

            options = [
                original,
                original.upper()
            ] + substitutions[original]

            self.assertIn(transformed, options)

    # Test 8 - Multiple word transformations
    def test_transform_multiple_words(self):

        words = ["orbit", "galaxy", "stars"]

        result = transform_words(words)

        self.assertEqual(len(result), 3)

        for original, transformed in zip(words, result):

            self.assertEqual(len(original), len(transformed))

    # Test 9 - Selected word length restrictions
    def test_word_selection_length(self):

        words = ["orbit", "galaxy", "stars"]

        result = select_theme_words(words, 10, 3)

        total_length = sum(len(word) for word in result)

        self.assertLessEqual(total_length, 10)

    # Test 10 - No duplicate selected words
    def test_word_selection_duplicates(self):

        words = ["orbit", "galaxy", "stars"]

        result = select_theme_words(words, 20, 3)

        self.assertEqual(len(result), len(set(result)))

    # Test 11 - Original word collection unchanged
    def test_word_collection_unchanged(self):

        words = ["orbit", "galaxy", "stars"]

        original_words = words.copy()

        select_theme_words(words, 20, 3)

        self.assertEqual(words, original_words)

    # Test 12 - Random insertion
    def test_random_insertion(self):

        result = insert_at_random_position("abcdef", "WORD")

        self.assertEqual(len(result), 10)

        self.assertIn("WORD", result)

        self.assertEqual(result.replace("WORD", "", 1), "abcdef")

    # Test 13 - Entropy for lowercase password
    def test_lowercase_entropy(self):

        result = calculate_entropy("abcdef")

        expected = 6 * math.log2(26)

        self.assertAlmostEqual(result, expected)

    # Test 14 - Entropy using all character types
    def test_full_pool_entropy(self):

        result = calculate_entropy("Abc123!")

        expected = 7 * math.log2(94)

        self.assertAlmostEqual(result, expected)

    # Test 15 - Empty password entropy
    def test_empty_password_entropy(self):

        self.assertEqual(calculate_entropy(""), 0)

    # Test 16 - Password strength boundaries
    def test_password_strength(self):

        self.assertEqual(classify_password_strength(0), "Very Weak")

        self.assertEqual(classify_password_strength(39.99), "Very Weak")

        self.assertEqual(classify_password_strength(40), "Weak")

        self.assertEqual(classify_password_strength(60), "Moderate")

        self.assertEqual(classify_password_strength(80), "Strong")

        self.assertEqual(classify_password_strength(100), "Very Strong")

    # Test 17 - Strengthened password length
    def test_strengthened_length(self):

        result = strengthen_password("abc123", 10)

        self.assertEqual(len(result), 16)

    # Test 18 - Original password preserved
    def test_strengthened_original_password(self):

        original = "abc123"

        result = strengthen_password(original, 10)

        self.assertTrue(result.startswith(original))

    # Test 19 - Random password regeneration
    def test_random_regeneration(self):

        settings = {
            "mode": "random",
            "password_length": 16,
            "uppercase_count": 3,
            "digit_count": 4,
            "symbol_count": 2,
            "lowercase_count": 7
        }

        result = regenerate_password(settings)

        self.assertEqual(len(result), 16)

        self.assertEqual(sum(c.isupper() for c in result), 3)

        self.assertEqual(sum(c.isdigit() for c in result), 4)

        self.assertEqual(sum(c in string.punctuation for c in result), 2)

        self.assertEqual(sum(c.islower() for c in result), 7)

    # Test 20 - Themed password regeneration
    def test_themed_regeneration(self):

        settings = {
            "mode": "themed",
            "password_length": 20,
            "selected_words": ["orbit", "stars"],
            "uppercase_count": 2,
            "digit_count": 3,
            "symbol_count": 2,
            "lowercase_count": 3
        }

        result = regenerate_password(settings)

        self.assertEqual(len(result), 20)

    # Test 21 - Regeneration after strengthening
    def test_strengthened_regeneration(self):

        settings = {
            "mode": "random",
            "password_length": 16,
            "uppercase_count": 3,
            "digit_count": 4,
            "symbol_count": 2,
            "lowercase_count": 7,
            "additional_length": 8
        }

        result = regenerate_password(settings)

        self.assertEqual(len(result), 24)


if __name__ == "__main__":
    unittest.main()
