"""Command-line interface for the Caesar cipher application."""

import argparse
import sys

from caesar import ALPHABET_SIZE, brute_force, decrypt, encrypt


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="caesar-cli",
        description="Encrypt and decrypt messages using the Caesar cipher.",
    )
    parser.add_argument(
        "mode",
        choices=["encrypt", "decrypt", "crack"],
        help="encrypt: encode a message | decrypt: decode with a known shift | "
        "crack: try all 26 shifts",
    )
    parser.add_argument("message", help="The message to process.")
    parser.add_argument(
        "-s",
        "--shift",
        type=int,
        default=3,
        help="Shift key (0-25). Default: 3. Not used in crack mode.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    shift = args.shift % ALPHABET_SIZE

    if args.mode == "encrypt":
        print(encrypt(args.message, shift))
    elif args.mode == "decrypt":
        print(decrypt(args.message, shift))
    else:  # crack
        for candidate_shift, text in brute_force(args.message):
            print(f"shift {candidate_shift:2d}: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
