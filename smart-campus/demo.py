"""Small repeatable CLI demonstration for Practice #13."""
import argparse

from booking import availability_message


def main():
    parser = argparse.ArgumentParser(description="Check a fictional Smart Campus room request.")
    parser.add_argument("--start", type=int, default=660, help="start minute after midnight")
    parser.add_argument("--duration", type=int, default=121, help="requested duration in minutes")
    parser.add_argument("--now", type=int, default=540, help="current minute after midnight")
    args = parser.parse_args()
    end = args.start + args.duration
    existing = [(600, 660), (900, 960)]
    print(availability_message(args.start, end, args.now, False, existing))


if __name__ == "__main__":
    main()
