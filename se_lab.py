
"""Example program for the Software Engineering lab."""

import subprocess


def calculate_total(price, quantity):
    """Return the total price."""
    total=price*quantity
    return total


def read_file(filename):
    """Read and return the contents of a file."""
    with open(filename, "r", encoding="utf-8") as file:
        data = file.read()
    return data


def run_command(command):
    """Run a command without invoking a shell."""
    subprocess.run(command, check=True, shell=False)


if __name__ == "__main__":
    print(calculate_total(100, 2))
