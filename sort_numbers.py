"""Prompt the user for four numbers and print them sorted ascending."""


def main() -> None:
    values = []
    for index in range(1, 5):
        while True:
            raw = input(f"Enter number {index}: ").strip()
            try:
                number = float(raw) if "." in raw else int(raw)
            except ValueError:
                print("Please enter a valid number.")
                continue
            values.append(number)
            break

    sorted_values = sorted(values)
    print("Sorted from lowest to highest:")
    print(" ".join(str(value) for value in sorted_values))


if __name__ == "__main__":
    main()
