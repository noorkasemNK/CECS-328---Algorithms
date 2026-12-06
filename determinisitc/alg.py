import re
import os


def parse_and_solve(content):
    content = content.strip()

    k_match = re.match(r'\{\s*(\d+)\s*,\s*\{(.+)\}\s*\}', content, re.DOTALL)
    if not k_match:
        return None, None, None

    k = int(k_match.group(1))
    numbers_str = k_match.group(2)

    # Parse the list of numbers
    numbers = [int(x.strip()) for x in numbers_str.split(',')]

    # Sort and find k-th smallest (1-indexed)
    sorted_numbers = sorted(numbers)
    result = sorted_numbers[k - 1]

    return k, numbers, result


def main():
    for i in range(1, 11):
        filename = f"{i}.txt"

        if not os.path.exists(filename):
            print(f"File {i}.txt: NOT FOUND")
            continue

        with open(filename, 'r') as f:
            content = f.read()

        k, numbers, result = parse_and_solve(content)

        if result is None:
            print(f"File {i}.txt: Could not parse input")
        else:
            print(f"File {i}.txt -> k={k}, answer = {result}")


if __name__ == "__main__":
    main()