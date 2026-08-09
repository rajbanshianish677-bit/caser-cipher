"""Caesar cipher core logic (shared by the serverless API handlers)."""

ALPHABET_SIZE = 26


def shift_char(char: str, shift: int) -> str:
    """Shift a single character, preserving case. Non-letters are unchanged."""
    if "a" <= char <= "z":
        base = ord("a")
    elif "A" <= char <= "Z":
        base = ord("A")
    else:
        return char
    return chr((ord(char) - base + shift) % ALPHABET_SIZE + base)


def encrypt(message: str, shift: int) -> str:
    """Encrypt a message by shifting letters forward by `shift` positions."""
    return "".join(shift_char(c, shift) for c in message)


def decrypt(ciphertext: str, shift: int) -> str:
    """Decrypt a message by shifting letters backward by `shift` positions."""
    return "".join(shift_char(c, -shift) for c in ciphertext)


def brute_force(ciphertext: str) -> list[tuple[int, str]]:
    """Return all 26 possible decryptions of a ciphertext."""
    return [(shift, decrypt(ciphertext, shift)) for shift in range(ALPHABET_SIZE)]
