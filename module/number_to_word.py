import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python number_to_word.py <number>")
        sys.exit(1)

    input_value = sys.argv[1]
    print(number_to_word(input_value))

def number_to_word(num_str):
    ones = [
        "Zero", "One", "Two", "Three", "Four",
        "Five", "Six", "Seven", "Eight", "Nine"
    ]

    teens = [
        "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen",
        "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"
    ]

    tens = [
        "", "", "Twenty", "Thirty", "Forty",
        "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
    ]

    is_negative = False
    if num_str.startswith("-"):
        is_negative = True
        num_str = num_str[1:]

    if not num_str.isdigit() or len(num_str) > 2:
        return "Invalid input"

    num = int(num_str)

    if num < 10:
        word = ones[num]
    elif 10 <= num < 20:
        word = teens[num - 10]
    else:
        word = tens[num // 10]
        if num % 10 != 0:
            word += " " + ones[num % 10]

    if is_negative:
        return "Minus " + word

    return word


# ---------- CLI ENTRY POINT ----------


if __name__ == "__main__":
    main()
