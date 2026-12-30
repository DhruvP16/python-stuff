import subprocess
import sys

# Test name and corresponding user inputs
tests = {
    "Test 1 - Normal random password": [
        "1", "16", "3", "4", "2"
    ],

    "Test 2 - Lowercase only": [
        "1", "10", "0", "0", "0"
    ],

    "Test 3 - Uppercase only": [
        "1", "10", "10", "0", "0"
    ],

    "Test 4 - Digits only": [
        "1", "10", "0", "10", "0"
    ],

    "Test 5 - Symbols only": [
        "1", "10", "0", "0", "10"
    ],

    "Test 6 - Minimum password length": [
        "1", "1", "0", "0", "0"
    ],

    "Test 7 - Maximum password length": [
        "1", "128", "32", "32", "32"
    ],

    "Test 8 - Invalid input validation": [
        "3", "hello", "1",
        "0", "129", "abc", "10",
        "-1", "11", "7",
        "4", "2",
        "2", "1"
    ],

    "Test 9 - Single themed word": [
        "2", "space", "20", "1", "2", "3", "2"
    ],

    "Test 10 - Multiple themed words": [
        "2", "space", "30", "3", "2", "2", "2"
    ],

    "Test 11 - Insufficient room for words": [
        "2", "space", "12", "3", "0", "0", "0"
    ],

    "Test 12 - Fallback word": [
        "2", "space", "4", "sun", "1", "0", "0", "0"
    ],

    "Test 13 - Custom theme": [
        "2", "custom",
        "engine, turbo, racing, speed",
        "30", "3", "2", "2", "2"
    ],

    "Test 14 - Duplicate custom words": [
        "2", "custom",
        "Turbo, turbo, ENGINE, engine, racing, , speed",
        "30", "4", "0", "0", "0"
    ],

    "Test 15 - Invalid custom words": [
        "2", "custom",
        "turbo, car123, racing!, speed, blue sky",
        "20", "2", "0", "0", "0"
    ],

    "Test 16 - All invalid custom words": [
        "2", "custom",
        "123, !!!, car123",
        "turbo, engine",
        "20", "2", "0", "0", "0"
    ],

    "Test 17 - Empty custom theme": [
        "2", "custom",
        ", , ,",
        "turbo, engine",
        "20", "2", "0", "0", "0"
    ],

    "Test 18 - Custom words too long": [
        "2", "custom",
        "mountain, basketball, university",
        "5", "car", "1", "0", "0", "0"
    ],

    "Test 19 - Invalid theme": [
        "2", "invalid", "gaming",
        "20", "2", "0", "0", "0"
    ],

    "Test 20 - Random portion security warning absent": [
        "2", "nature", "40", "1", "4", "4", "4"
    ]
}


# Create test output file
with open("test_results.txt", "w") as output_file:

    for test_name, inputs in tests.items():

        print(f"Running {test_name}...")

        output_file.write("=" * 60 + "\n")
        output_file.write(test_name + "\n")
        output_file.write("=" * 60 + "\n")

        output_file.write(f"Inputs: {inputs}\n\n")

        try:

            result = subprocess.run(
                [sys.executable, "password_generator.py"],
                input="\n".join(inputs) + "\n",
                capture_output=True,
                text=True,
                timeout=5
            )

            # Write program output
            output_file.write(result.stdout)

            # Write any errors
            if result.stderr:
                output_file.write("\nErrors:\n")
                output_file.write(result.stderr)

            output_file.write(f"\nExit code: {result.returncode}\n")

        except subprocess.TimeoutExpired:
            output_file.write("\nERROR: Test timed out.\n")

        output_file.write("\n\n")


print("\nTesting complete!")
print("Results saved to test_results.txt")
