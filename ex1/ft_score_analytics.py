#!/usr/bin/python3
import sys


def covertnum(text: str) -> int:
    number: int = int(text)
    return number


def create_array(length: int) -> list:
    convert_nb: list[int] = []
    print_error: int = 0
    for param in sys.argv[1:]:
        try:
            convert_nb.append(covertnum(param))
        except Exception:
            print(f"Invalid parameter: '{param}'")
            print_error += 1
    if print_error == length-1:
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              " <score1> <score2> ...")
    return (convert_nb)


def main() -> None:
    print("=== Player Score Analytics ===")
    length: int = len(sys.argv)
    if length == 1:
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              " <score1> <score2> ...")
        return
    num_list: list[int] = create_array(length)

    if len(num_list) == 0:
        print("No scores provided. Usage: python3 ft_score_analytics.py"
              " <score1> <score2> ...")
        return
    
    print(f"Total Player: {len(num_list)}")
    print(f"Total score: {sum(num_list)}")
    print(f"Average score: {sum(num_list) / len(num_list)}")
    print(f"High score: {max(num_list)}")
    print(f"Low score: {min(num_list)}")
    print(f"Score range: {}")

if __name__ == "__main__":
    main()
