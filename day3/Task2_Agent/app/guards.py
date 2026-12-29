
import re


def validate_input(text):
    if not isinstance(text, str) or not text.strip():
        return False, "Input cannot be empty."

    if len(text) > 2000:
        return False, "Input is too long."

    # Do not accept passwords or OTPs as agent input.
    sensitive_patterns = [
        r"password\s*[:=]\s*\S+",
        r"otp\s*[:=]\s*\d+"
    ]

    for pattern in sensitive_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return False, "Sensitive information detected. Do not share passwords or OTPs."

    return True, "Input accepted."


def validate_output(text):
    if not isinstance(text, str):
        return "Output could not be generated."

    if len(text) > 5000:
        return text[:5000]

    return text
