"""Lightweight barcode generator helpers without external deps.

This module used to rely on the `python-barcode` package only to compute
valid numbers (with check digits). We implement the minimal algorithms
needed here to avoid that dependency.
"""

import random
import string


def _random_digits(n, first_non_zero=True):
    if n <= 0:
        return ""
    if first_non_zero:
        first = str(random.randint(1, 9))
        rest = "".join(str(random.randint(0, 9)) for _ in range(n - 1))
        return first + rest
    return "".join(str(random.randint(0, 9)) for _ in range(n))


def _check_digit_ean13(base12):
    # weights: 1 on odd positions, 3 on even (from left, 1-indexed)
    s = 0
    for i, ch in enumerate(base12, start=1):
        d = ord(ch) - 48
        s += d if i % 2 else d * 3
    return str((10 - (s % 10)) % 10)


def _check_digit_ean8(base7):
    # weights: 3 on odd positions, 1 on even (from left, 1-indexed)
    s = 0
    for i, ch in enumerate(base7, start=1):
        d = ord(ch) - 48
        s += d * 3 if i % 2 else d
    return str((10 - (s % 10)) % 10)


def _check_digit_upca(base11):
    # UPC-A: weights 3 on odd positions, 1 on even (from left, 1-indexed)
    s = 0
    for i, ch in enumerate(base11, start=1):
        d = ord(ch) - 48
        s += d * 3 if i % 2 else d
    return str((10 - (s % 10)) % 10)


def get_random_number():
    # Backward compatible generator of 12-digit base for EAN-13
    return _random_digits(12)


def generate_ean(barcode_type):
    """Generate a plausible barcode string for the given type.

    Supported types: 'ean13'/'ean', 'ean8', 'upca'. Others fallback to EAN-13.
    """
    btype = (barcode_type or "ean13").lower()

    if btype in {"ean", "ean13"}:
        base = _random_digits(12)
        return base + _check_digit_ean13(base)
    if btype == "ean8":
        base = _random_digits(7)
        return base + _check_digit_ean8(base)
    if btype == "upca":
        base = _random_digits(11)
        return base + _check_digit_upca(base)
    if btype in {"code128", "code39"}:
        # Alphanumeric payload for symbologies that don't enforce a check digit
        chars = string.ascii_uppercase + string.digits
        return "".join(random.choice(chars) for _ in range(10))

    # Fallback: return a valid EAN-13 number to ensure downstream
    # image generation works even if a non-EAN type is selected.
    base = _random_digits(12)
    return base + _check_digit_ean13(base)
