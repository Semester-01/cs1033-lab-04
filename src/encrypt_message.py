# Exercise L4.E3 - Encrypt a message by converting each character's ASCII code to a given base (1 < base <= 10)


def to_base(num, base):
    if num == 0:
        return "0"
    digits = []
    while num > 0:
        digits.append(str(num % base))
        num //= base
    digits.reverse()
    return "".join(digits)


def encrypt_message(message, base):
    if not (1 < base <= 10):
        raise ValueError("Base must satisfy 1 < base <= 10")
    parts = []
    for ch in message:
        parts.append(to_base(ord(ch), base))
    return "".join(parts)


def main():
    message = input("Enter message: ")
    base = int(input("Enter base: "))
    if not (1 < base <= 10):
        print("Invalid base")
        return
    print(encrypt_message(message, base))


if __name__ == "__main__":
    main()
