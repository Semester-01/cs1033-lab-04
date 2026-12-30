# Lab 04 - Loop Control Structures

CS1033 Programming Fundamentals  
Department of Computer Science and Engineering, University of Moratuwa

## Overview

Three exercises covering sentinel-controlled `while` loops, nested loops, and iterative base conversion:

1. **L4.E1** - Primality testing loop (`src/prime.py`)
2. **L4.E2** - Counting abundant numbers up to `n` (`src/abundant_numbers.py`)
3. **L4.E3** - ASCII base-conversion message encryption (`src/encrypt_message.py`)

## Repository Layout

```text
.
├── src/
│   ├── prime.py
│   ├── abundant_numbers.py
│   └── encrypt_message.py
└── README.md
```

---

## Exercise L4.E1 - Prime Number Checker

Continuously reads integers until a negative number is entered, printing `prime` or `non-prime` for each non-negative input (`0` and `1` are non-prime). Divisors are checked up to $\lfloor\sqrt{n}\rfloor$.

```mermaid
flowchart TD
    A([Start]) --> B[/Read integer n/]
    B --> C{n < 0?}
    C -- Yes --> Z([Stop])
    C -- No --> D{n < 2?}
    D -- Yes --> E[/Print: non-prime/]
    E --> B
    D -- No --> F["d = 2, prime = True"]
    F --> G{"d * d <= n?"}
    G -- Yes --> H{"n % d == 0?"}
    H -- Yes --> I["prime = False"]
    I --> K
    H -- No --> J["d = d + 1"]
    J --> G
    G -- No --> K{prime?}
    K -- Yes --> L[/Print: prime/]
    K -- No --> E
    L --> B
```

### Sample Run

```text
$ python src/prime.py
1
non-prime
2
prime
3
prime
4
non-prime
5
prime
-1
```

---

## Exercise L4.E2 - Abundant Numbers

Counts integers in `2..n` whose proper divisors sum to strictly more than the number itself. Rejects inputs smaller than `2` with `Invalid Input`.

```mermaid
flowchart TD
    A([Start]) --> B[/Input integer n/]
    B --> C{n < 2?}
    C -- Yes --> D[/Output: Invalid Input/]
    D --> Z([Stop])
    C -- No --> E["count = 0<br/>num = 2"]
    E --> F{num <= n?}
    F -- No --> M[/Output count of abundant numbers/]
    M --> Z
    F -- Yes --> G["divisor_sum = 1<br/>d = 2"]
    G --> H{"d * d <= num?"}
    H -- Yes --> I{"num % d == 0?"}
    I -- Yes --> J["Add d and num//d (if distinct) to divisor_sum"]
    I -- No --> K["d = d + 1"]
    J --> K
    K --> H
    H -- No --> L{"divisor_sum > num?"}
    L -- Yes --> N["count = count + 1"]
    L -- No --> O["num = num + 1"]
    N --> O
    O --> F
```

### Sample Run

```text
Input number: 15
Number of abundant numbers from 1 to 15 is 1
```

---

## Exercise L4.E3 - Base-Conversion Encryption

Converts each character's ASCII code into the specified base ($1 < \text{base} \le 10$) using repeated division and concatenates the results in order.

```mermaid
flowchart TD
    A([Start]) --> B[/Input message, base/]
    B --> C{"1 < base <= 10?"}
    C -- No --> D[/Output: Invalid base/]
    D --> Z([Stop])
    C -- Yes --> E["encrypted = ''"]
    E --> F{More characters in message?}
    F -- No --> K[/Output encrypted/]
    K --> Z
    F -- Yes --> G["val = ord(char)<br/>digits = ''"]
    G --> H{val > 0?}
    H -- Yes --> I["digits = str(val % base) + digits<br/>val = val // base"]
    I --> H
    H -- No --> J["encrypted = encrypted + digits"]
    J --> F
```

### Sample Run

```text
Enter message: Welcome to CSE
Enter base: 4
111312111230120312331231121120013101233200100311031011
```
