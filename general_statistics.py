import sys
import statistics


def main():
    lines = [line for line in sys.stdin if line.strip()]

    numbers = [len(line.split()) for line in lines]

    if not numbers:
        print("Error: no non-empty lines found.", file=sys.stderr)
        sys.exit(1)

    print(f"Minimum:            {min(numbers)}")
    print(f"Maximum:            {max(numbers)}")
    print(f"Mean:               {statistics.mean(numbers)}")
    print(f"Median:             {statistics.median(numbers)}")
    print(f"Standard deviation: {statistics.stdev(numbers) if len(numbers) > 1 else 0}")
    print(f"Sum:                {sum(numbers)}")


if __name__ == "__main__":
    main()
