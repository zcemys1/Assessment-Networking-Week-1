"""A CLI application for interacting with the Postcode API."""

from argparse import ArgumentParser

from postcode_functions import get_postcode_completions, validate_postcode


def create_parser() -> ArgumentParser:
    """Creates the command-line argument parser."""
    parser = ArgumentParser(description="Validate/Search for postcode")
    parser.add_argument(
        "--mode",
        "-m",
        required=True,
        choices=["validate", "complete"],
        help="Enter desired choice",
    )
    parser.add_argument("postcode", type=str, help="Enter postcode")
    return parser


def clean_postcode(postcode: str) -> str:
    """Cleans the postcode in uppercase with no whitepsace"""
    return postcode.strip().upper()


def validate_message(postcode: str) -> str:
    """Returns the message saying whether the postcode is valid."""
    postcode = clean_postcode(postcode)
    if validate_postcode(postcode):
        return f"{postcode} is a valid postcode."
    return f"{postcode} is not a valid postcode."


def complete_message(postcode: str) -> str:
    """Returns up to 5 completions, one per line, or a no-matches message."""
    postcode = clean_postcode(postcode)
    completions = get_postcode_completions(postcode)[:5]
    if not completions:
        return f"No matches for {postcode}."
    return "\n".join(completions)


if __name__ == "__main__":
    args = create_parser().parse_args()
    if args.mode == "validate":
        print(validate_message(args.postcode))
    else:
        print(complete_message(args.postcode))
