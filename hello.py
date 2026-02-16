import argparse


def greet(name="World"):
    return f"Hello, {name}!"


def reverse_greet(name="World"):
    return f"Hello, {name[::-1]}!"


def main():
    parser = argparse.ArgumentParser(description="Greet someone!")
    parser.add_argument("name", nargs="?", default="World", help="Name to greet")
    parser.add_argument("--shout", action="store_true", help="SHOUT the greeting")
    args = parser.parse_args()

    message = greet(args.name)
    if args.shout:
        message = message.upper()
    print(message)


if __name__ == "__main__":
    main()
