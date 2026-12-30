# Exercise L4.E2 - Count abundant numbers from 2 to n inclusive
import math


def sum_proper_divisors(num):
    if num < 2:
        return 0
    total = 1
    limit = int(math.isqrt(num))
    for d in range(2, limit + 1):
        if num % d == 0:
            total += d
            other = num // d
            if other != d:
                total += other
    return total


def count_abundant(n):
    count = 0
    for num in range(2, n + 1):
        if sum_proper_divisors(num) > num:
            count += 1
    return count


def main():
    n = int(input("Input number: "))
    if n < 2:
        print("Invalid Input")
        return
    count = count_abundant(n)
    print(f"Number of abundant numbers from 1 to {n} is {count}")


if __name__ == "__main__":
    main()
