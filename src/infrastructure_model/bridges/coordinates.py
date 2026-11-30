"""Strict decoder for legacy NBI Item 16/17 coordinates.

Legacy NBI coordinates are fixed-width DMS strings:
latitude DDMMSScc (8 digits), longitude DDDMMSScc (9 digits).
The longitude sign is not encoded in the legacy field and must be supplied
from independently established jurisdiction/hemisphere metadata.
"""

from __future__ import annotations


def decode_nbi_dms(value: object, *, degree_digits: int, sign: int) -> float | None:
    """Decode a legacy NBI DMS coordinate to signed decimal degrees.

    Blank and all-zero values are treated as missing. Malformed values raise
    ValueError rather than being silently repaired or normalized.
    """
    if degree_digits not in (2, 3):
        raise ValueError("degree_digits must be 2 for latitude or 3 for longitude")
    if sign not in (-1, 1):
        raise ValueError("sign must be -1 or 1")
    if value is None:
        return None

    token = str(value).strip()
    if not token or set(token) == {"0"}:
        return None

    expected_width = degree_digits + 6
    if len(token) != expected_width or not token.isdigit():
        raise ValueError(f"coordinate must contain exactly {expected_width} digits")

    degrees = int(token[:degree_digits])
    minutes = int(token[degree_digits : degree_digits + 2])
    seconds = int(token[degree_digits + 2 : degree_digits + 4])
    hundredths = int(token[degree_digits + 4 :])

    maximum_degrees = 90 if degree_digits == 2 else 180
    if minutes >= 60 or seconds >= 60:
        raise ValueError("minutes and seconds must be below 60")
    if degrees > maximum_degrees:
        raise ValueError("degrees exceed coordinate limit")
    if degrees == maximum_degrees and (minutes or seconds or hundredths):
        raise ValueError("coordinate exceeds pole or antimeridian")

    decimal_degrees = degrees + minutes / 60 + (seconds + hundredths / 100) / 3600
    return sign * decimal_degrees
