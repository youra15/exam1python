def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digit = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if not 2 <= from_base <= 36 or not 2 <= to_base <= 36 or number == "":
        return "ERROR"
    if not number.isalnum() or number.lower().startswith("0x"):
        return "ERROR"
    try:
        decimal = int(number, from_base)
    except Exception:
        return "ERROR"
    tmp = ""
    if decimal == 0:
        return "0"
    while decimal > 0:
        c = decimal % to_base
        tmp += digit[c]
        decimal //= to_base
    return tmp[::-1]
