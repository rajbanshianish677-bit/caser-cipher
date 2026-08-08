"""Tests for the Caesar cipher core logic."""

from caesar import brute_force, decrypt, encrypt


def test_encrypt_basic():
    assert encrypt("abc", 3) == "def"


def test_encrypt_wraps_around_alphabet():
    assert encrypt("xyz", 3) == "abc"


def test_encrypt_preserves_case():
    assert encrypt("Hello World", 3) == "Khoor Zruog"


def test_non_letters_unchanged():
    assert encrypt("Hello, World! 123", 3) == "Khoor, Zruog! 123"


def test_decrypt_reverses_encrypt():
    message = "Attack at Dawn! 42"
    for shift in range(26):
        assert decrypt(encrypt(message, shift), shift) == message


def test_shift_larger_than_alphabet():
    assert encrypt("abc", 29) == encrypt("abc", 3)


def test_zero_shift_is_identity():
    assert encrypt("Hello", 0) == "Hello"


def test_brute_force_contains_original():
    message = "Secret Message"
    ciphertext = encrypt(message, 7)
    results = brute_force(ciphertext)
    assert len(results) == 26
    assert (7, message) in results
