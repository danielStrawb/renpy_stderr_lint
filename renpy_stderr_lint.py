"A porgram to check RenPy's linitng file for errors. I made it for my CI/CD pipeline."
import argparse
import sys
import re

patterns = {
    "EXPECTED_STATEMENT": r'File \".+\", line \d+: expected statement.',
    # "NOT_AN_IMAGE"        : r".+ is not an image.",
    "IN_SCRIPT"         : r'File \".+\", line \d+, in script'
}

def lint(file_name: str) -> int:
    "Linting file checker for errors, returns a number of defined errors"
    number_of_errors = 0

    with open(file_name, mode='r', encoding='utf-8') as file:
        lines = file.readlines()

        for line in lines:
            for error_name, error_pattern in patterns.items():
                if re.findall(error_pattern, line):
                    print(f"[{error_name}] {line.strip()}")
                    number_of_errors += 1

    return number_of_errors

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('filename')
    args = parser.parse_args()

    filename = args.filename
    errors_count = lint(filename)

    sys.exit(1 if errors_count > 0 else 0)
        
