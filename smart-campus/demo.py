"""Small repeatable CLI demo for the baseline checker."""
import argparse
from booking import can_book


def main():
    parser = argparse.ArgumentParser(description="Check a fictional Smart Campus room request.")
    parser.add_argument("--start", type=int, default=660)
    parser.add_argument("--duration", type=int, default=121)
    parser.add_argument("--now", type=int, default=540)
    args = parser.parse_args()
    existing = [(600, 660), (900, 960)]
    result = can_book(args.start, args.start + args.duration, args.now, False, existing)
    print("Available." if result else "Unavailable.")


if __name__ == "__main__":
    main()
