import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="My first argument parser")
    parser.add_argument("--name", type=str, default="World")
    parser.add_argument("--uppercase", action="store_true")
    args = parser.parse_args()
    result = f"Hello, {args.name}! Welcome to data-service."
    if args.uppercase:
        result = result.upper()
    print(result)
