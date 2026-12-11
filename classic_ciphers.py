"""Part A: Caesar, monoalphabetic substitution and Vigenere ciphers."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def caesar_encrypt(message, shift):
    """Shift A-Z by `shift`; keep other characters unchanged.

    >>> caesar_encrypt("HELLO", 3)
    'KHOOR'
    >>> caesar_encrypt("Hello, World!", 26)
    'HELLO, WORLD!'
    """
    result = []
    for char in message.upper():
        if char in ALPHABET:
            result.append(ALPHABET[(ALPHABET.index(char) + shift) % 26])
        else:
            result.append(char)
    return "".join(result)


def caesar_decrypt(message, shift):
    """
    >>> caesar_decrypt("KHOOR", 3)
    'HELLO'
    """
    return caesar_encrypt(message, -shift)


def substitute(message, cipher_alphabet):
    """Replace each letter using a 26-letter permutation.

    >>> substitute("HELLO", "QWERTYUIOPASDFGHJKLZXCVBNM")
    'ITSSG'
    """
    cipher_alphabet = cipher_alphabet.upper()
    if sorted(cipher_alphabet) != list(ALPHABET):
        raise ValueError("Cipher alphabet must contain A-Z exactly once")
    return message.upper().translate(str.maketrans(ALPHABET, cipher_alphabet))


def substitute_decrypt(message, cipher_alphabet):
    """
    >>> substitute_decrypt("ITSSG", "QWERTYUIOPASDFGHJKLZXCVBNM")
    'HELLO'
    """
    cipher_alphabet = cipher_alphabet.upper()
    if sorted(cipher_alphabet) != list(ALPHABET):
        raise ValueError("Cipher alphabet must contain A-Z exactly once")
    return message.upper().translate(str.maketrans(cipher_alphabet, ALPHABET))


def _vigenere(message, key, direction):
    key = key.upper()
    if not key or any(char not in ALPHABET for char in key):
        raise ValueError("Key must contain letters A-Z only")
    result = []
    used = 0
    for char in message.upper():
        if char in ALPHABET:
            shift = ALPHABET.index(key[used % len(key)])
            result.append(caesar_encrypt(char, direction * shift))
            used += 1
        else:
            result.append(char)
    return "".join(result)


def vigenere_encrypt(message, key):
    """
    >>> vigenere_encrypt("HELLO", "KEY")
    'RIJVS'
    """
    return _vigenere(message, key, 1)


def vigenere_decrypt(message, key):
    """
    >>> vigenere_decrypt("RIJVS", "KEY")
    'HELLO'
    """
    return _vigenere(message, key, -1)
