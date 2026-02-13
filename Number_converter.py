def convert_number(n):
    """
    Convert a number to its English word representation.

    Args:
        n (int): The number to convert

    Returns:
        str: The English word representation of the number
    """
    if n == 0:
        return 'zero'
    result = ''
    if n >= 1000000000:
        billions = n // 1000000000
        result += convert_hundreds(billions) + ' billion'
        n %= 1000000000
        if n > 0:
            result += ' '
    if n >= 1000000:
        millions = n // 1000000
        result += convert_hundreds(millions) + ' million'
        n %= 1000000
        if n > 0:
            result += ' '
    if n >= 1000:
        thousands = n // 1000
        result += convert_hundreds(thousands) + ' thousand'
        n %= 1000
        if n > 0:
            result += ' '
    if n > 0:
        result += convert_hundreds(n)
    return result


def convert_hundreds(n):
    """
    Convert a number less than 1000 to its English word representation.

    Args:
        n (int): The number to convert (0-999)

    Returns:
        str: The English word representation of the number
    """
    result = ''
    if n >= 100:
        result += rep[n // 100] + ' hundred'
        n %= 100
        if n > 0:
            result += ' '
    if n >= 20:
        result += rep[(n // 10) * 10]
        if n % 10 > 0:
            result += ' ' + rep[n % 10]
    elif n > 0:
        result += rep[n]
    return result


num = int(input())
rep = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: "five", 6: 'six', 7: 'seven',
       8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven',
       12: 'twelve', 13: 'thirteen', 14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen',
       18: 'eighteen', 19: 'nineteen', 20: 'twenty', 30: 'thirty', 40: 'forty',
       50: 'fifty', 60: 'sixty', 70: 'seventy', 80: 'eighty',
       90: 'ninety', 100: 'hundred', 1000: 'thousand', 1000000: 'million', 1000000000: 'billion'}

print(convert_number(num))
