import random
from pathlib import Path


def write_random_numbers(filename: str, n: int) -> None:
    """Write a line of n random integers in the range [1, 1000] to a text file."""
    if n < 0:
        raise ValueError("The number of items n cannot be negative.")

    numbers = [str(random.randint(1, 1000)) for _ in range(n)]
    file_path = Path(__file__).resolve().parent / filename
    file_path.write_text(" ".join(numbers) + "\n", encoding="utf-8")


if __name__ == "__main__":
    file_name = input("Enter file name: ").strip()
    count = int(input("Enter count n: ").strip())
    write_random_numbers(file_name, count)
    print(f"Done! {count} random numbers saved to {file_name}.")