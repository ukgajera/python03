#!/usr/bin/python3
import sys


def main() -> None:
    print("=== Command Quest ===")
    length: int = len(sys.argv)
    print(f"Program name: {sys.argv[0]}")
    if length > 1:
        print(f"Arguments received: {length-1}")
        nb = 1
        for i in sys.argv[1:]:
            print(f"Argument {nb}: {i}")
            nb += 1
    else:
        print("No arguments provided!")
    print(f"Total argument: {length}")


if __name__ == "__main__":
    main()
