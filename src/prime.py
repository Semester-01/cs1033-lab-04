# Exercise L4.E1 - Check whether each entered integer is prime until a negative integer is entered
import math


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = int(math.isqrt(n))
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


def main():
    while True:
        n = int(input())
        if n < 0:
            break
        if is_prime(n):
            print("prime")
        else:
            print("non-prime")


if __name__ == "__main__":
    main()
