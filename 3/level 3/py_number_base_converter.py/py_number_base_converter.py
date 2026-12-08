def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # validate bases
    if from_base < 2 or from_base > 36 or to_base < 2 or to_base > 36:
        return "ERROR"

    # validate each character is valid for the given base
    for char in number.upper():
        if char not in digits[:from_base]:
            return "ERROR"

    # step 1: convert to decimal (no enumerate, no power)
    decimal = int(number, from_base)
    # for char in number.upper():
    #     decimal = decimal * from_base + digits.index(char)

    # step 2: convert decimal to target base
    if decimal == 0:
        return "0"

    result = ""
    while decimal > 0:
        result = digits[decimal % to_base] + result
        decimal //= to_base

    return result


if __name__ == "__main__":
    print(number_base_converter("01011111", 2, 10))   # "10"
    # print(number_base_converter("FF", 16, 10))    # "255"
    # print(number_base_converter("255", 10, 16))   # "FF"
    # print(number_base_converter("123", 10, 2))    # "1111011"
    # print(number_base_converter("Z", 36, 10))     # "35"
    # print(number_base_converter("35", 10, 36))    # "Z"
    # print(number_base_converter("123", 1, 10))    # "ERROR"
    # print(number_base_converter("G", 16, 10))     # "ERROR"