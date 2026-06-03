import re


CARD_NETWORKS = [
    {
        "name": "Visa",
        "pattern": r"^4",
        "lengths": [13, 16, 19],
        "details": "Prefix: 4 | Length: 13, 16, or 19 digits"
    },
    {
        "name": "Mastercard",
        "pattern": r"^(5[1-5]|2[2-7])",
        "lengths": [16],
        "details": "Prefix: 51–55 or 2221–2720 | Length: 16 digits"
    },
    {
        "name": "American Express",
        "pattern": r"^3[47]",
        "lengths": [15],
        "details": "Prefix: 34 or 37 | Length: 15 digits"
    },
    {
        "name": "Discover",
        "pattern": r"^(6011|65|64[4-9]|622)",
        "lengths": [16, 19],
        "details": "Prefix: 6011, 622–629, 644–649, 65 | Length: 16–19 digits"
    },
    {
        "name": "JCB",
        "pattern": r"^35(2[89]|[3-8])",
        "lengths": [16, 17, 18, 19],
        "details": "Prefix: 3528–3589 | Length: 16–19 digits"
    },
    {
        "name": "Verve",
        "pattern": r"^(6500|6509|6650)",
        "lengths": [16, 19],
        "details": "Prefix: 6500, 6509, 6650 | Nigerian debit network"
    },
    {
        "name": "UnionPay",
        "pattern": r"^62",
        "lengths": [16, 17, 18, 19],
        "details": "Prefix: 62 | Length: 16–19 digits"
    },
    {
        "name": "Diners Club",
        "pattern": r"^(30[0-5]|36|38)",
        "lengths": [14, 16, 19],
        "details": "Prefix: 300–305, 36, 38 | Length: 14, 16, or 19 digits"
    },
]


def luhn_check(number: str) -> bool:
    """Validate a card number using the Luhn algorithm."""
    digits = number.replace(" ", "").replace("-", "")
    if not digits.isdigit():
        return False

    total = 0
    alternate = False
    for i in range(len(digits) - 1, -1, -1):
        n = int(digits[i])
        if alternate:
            n *= 2
            if n > 9:
                n -= 9
        total += n
        alternate = not alternate

    return total % 10 == 0


def detect_card_type(card_number: str) -> dict:
    """
    Detect the type of a debit/credit card based on its number.

    Args:
        card_number: Card number as a string (spaces and dashes are ignored).

    Returns:
        A dict with keys:
            - network (str): Detected network name, or 'Unknown'.
            - details (str): BIN/length info for the network.
            - valid_luhn (bool): Whether the number passes the Luhn check.
            - valid_length (bool): Whether the length matches the network.
            - digits (str): Cleaned digit-only version of the input.
    """
    digits = card_number.replace(" ", "").replace("-", "")

    if not digits.isdigit():
        return {
            "network": "Unknown",
            "details": "Input contains non-numeric characters.",
            "valid_luhn": False,
            "valid_length": False,
            "digits": digits,
        }

    matched_network = None
    for network in CARD_NETWORKS:
        if re.match(network["pattern"], digits):
            matched_network = network
            break

    if not matched_network:
        return {
            "network": "Unknown",
            "details": "No matching card network found for this prefix.",
            "valid_luhn": luhn_check(digits),
            "valid_length": False,
            "digits": digits,
        }

    valid_length = len(digits) in matched_network["lengths"]
    valid_luhn = luhn_check(digits) if valid_length else False

    return {
        "network": matched_network["name"],
        "details": matched_network["details"],
        "valid_luhn": valid_luhn,
        "valid_length": valid_length,
        "digits": digits,
    }


def print_result(card_number: str) -> None:
    """Detect and pretty-print the card type result."""
    result = detect_card_type(card_number)
    print(f"\nCard Number : {card_number}")
    print(f"Network     : {result['network']}")
    print(f"Details     : {result['details']}")
    print(f"Valid Length: {'Yes' if result['valid_length'] else 'No'}")
    print(f"Luhn Valid  : {'Yes' if result['valid_luhn'] else 'No'}")
    status = "✓ Looks good" if result["valid_length"] and result["valid_luhn"] else "✗ Invalid card number"
    print(f"Status      : {status}")
    print("-" * 45)


if __name__ == "__main__":
    test_cards = [
        "4532 0151 1283 0366",   # Visa
        "5425 2334 3010 9903",   # Mastercard
        "3714 496353 98431",     # American Express
        "6011 1111 1111 1117",   # Discover
        "3566 0020 2036 0505",   # JCB
        "6521 9300 0000 0000",   # Verve
        "6250 9413 0000 0029",   # UnionPay
        "3056 9309 0259 04",     # Diners Club
        "1234 5678 9012 3456",   # Unknown
    ]

    print("=" * 45)
    print("       DEBIT CARD TYPE DETECTOR")
    print("=" * 45)

    for card in test_cards:
        print_result(card)

    print("\nYou can also call detect_card_type(card_number) directly.")
    print("Example:")
    print('  from card_detector import detect_card_type')
    print('  result = detect_card_type("4111 1111 1111 1111")')
    print('  print(result["network"])  # Visa')