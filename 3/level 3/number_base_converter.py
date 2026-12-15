def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    if not 2 <= from_base <= 36 or not 2 <= to_base <= 36 or not number:
        return "ERROR"

    sign = -1 if number[0] == "-" else 1
    if number[0] in "+-":
        number = number[1:]
    if not number:
        return "ERROR"

    value = 0
    for c in number:
        c = c.upper()
        if c not in digits[:from_base]:
            return "ERROR"
        value = value * from_base + digits.index(c)

    if value == 0:
        return "0"

    result = ""
    while value:
        result = digits[value % to_base] + result
        value //= to_base

    return ("-" if sign == -1 else "") + result
