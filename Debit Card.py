"""
Debit Card Type Detector
Identifies the card network from a card number using BIN prefix rules,
validates the length, and runs a Luhn check.
"""

import re


NETWORKS = [
    {
        "name": "Visa",
        "pattern": re.compile(r"^4"),
        "lengths": [13, 16, 19],
        "details": "Prefix: 4 | Length: 13, 16, or 19 digits",
    },
    {
        "name": "Mastercard",
        "pattern": re.compile(r"^(5[1-5]|2[2-7])"),
        "lengths": [16],
        "details": "Prefix: 51–55 or 2221–2720 | Length: 16 digits",
    },
    {
        "name": "American Express",
        "pattern": re.compile(r"^3[47]"),
        "lengths": [15],
        "details": "Prefix: 34 or 37 | Length: 15 digits",
    },
    {
        "name": "Discover",
        "pattern": re.compile(r"^(6011|65|64[4-9]|622)"),
        "lengths": [16, 19],
        "details": "Prefix: 6011, 622–629, 644–649, 65 | Length: 16–19 digits",
    },
    {
        "name": "JCB",
        "pattern": re.compile(r"^35(2[89]|[3-8])"),
        "lengths": [16, 17, 18, 19],
        "details": "Prefix: 3528–3589 | Length: 16–19 digits",
    },
    {
        "name": "Verve",
        "pattern": re.compile(r"^(6500|6509|6650)"),
        "lengths": [16, 19],
        "details": "Prefix: 6500, 6509, 6650 | Nigerian domestic debit network",
    },
    {
        "name": "UnionPay",
        "pattern": re.compile(r"^62"),
        "lengths": [16, 17, 18, 19],
        "details": "Prefix: 62 | Length: 16–19 digits",
    },
    {
        "name": "Diners Club",
        "pattern": re.compile(r"^(30[0-5]|36|38)"),
        "lengths": [14, 16, 19],
        "details": "Prefix: 300–305, 36, 38 | Length: 14, 16, or 19 digits",
    },
]


def luhn_check(card_number: str) -> bool:
    """Return True if the card number passes the Luhn algorithm."""
    digits = re.sub(r"\D", "", card_number)
    total = 0
    alternate = False
    for ch in reversed(digits):
        n = int(ch)
        if alternate:
            n *= 2
            if n > 9:
                n -= 9
        total += n
        alternate = not alternate
    return total % 10 == 0


def detect_card(card_number: str) -> dict:
    """
    Detect the debit card network from a card number.

    Parameters
    ----------
    card_number : str
        Card number string; spaces and dashes are stripped automatically.

    Returns
    -------
    dict with keys:
        - network     : str  — network name or 'Unknown'
        - valid_luhn  : bool — True if Luhn check passes
        - valid_length: bool — True if length matches the network's spec
        - details     : str  — human-readable BIN info
        - digits      : str  — cleaned digit-only string
    """
    digits = re.sub(r"\D", "", card_number)

    result = {
        "network": "Unknown",
        "valid_luhn": False,
        "valid_length": False,
        "details": "No matching network found",
        "digits": digits,
    }

    for network in NETWORKS:
        if network["pattern"].match(digits):
            result["network"] = network["name"]
            result["details"] = network["details"]
            result["valid_length"] = len(digits) in network["lengths"]
            result["valid_luhn"] = luhn_check(digits)
            break

    return result


def format_result(result: dict) -> str:
    """Return a formatted string summary of the detection result."""
    lines = [
        f"  Network      : {result['network']}",
        f"  Digits       : {result['digits']}",
        f"  Length       : {len(result['digits'])} ({'valid' if result['valid_length'] else 'invalid'})",
        f"  Luhn check   : {'passed' if result['valid_luhn'] else 'failed'}",
        f"  Info         : {result['details']}",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI usage
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_cards = [
        ("Visa",             "4532 0151 1283 0366"),
        ("Mastercard",       "5425 2334 3010 9903"),
        ("American Express", "3714 496353 98431"),
        ("Discover",         "6011 1111 1111 1117"),
        ("JCB",              "3566 0020 2036 0505"),
        ("Verve",            "6500 0000 0000 0000"),
        ("UnionPay",         "6212 3456 7890 1234"),
        ("Diners Club",      "3852 0000 0232 37"),
        ("Unknown",          "9999 9999 9999 9999"),
    ]

    print("=" * 52)
    print("        DEBIT CARD TYPE DETECTOR")
    print("=" * 52)

    for label, number in test_cards:
        result = detect_card(number)
        print(f"\n[{label}] Input: {number}")
        print(format_result(result))

    print("\n" + "=" * 52)
    print("Interactive mode — type a card number to check.")
    print("Press Ctrl+C to quit.")
    print("=" * 52)

    while True:
        try:
            raw = input("\nCard number: ").strip()
            if not raw:
                continue
            result = detect_card(raw)
            print(format_result(result))
        except KeyboardInterrupt:
            print("\nGoodbye.")
            break