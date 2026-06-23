from functools import lru_cache

FIVE_NAMES =["Ranjan", "Amit", "Suresh", "Priya", "Anjali"]

AGES = [25, 30, 28, 22, 27]

MAP_NAME_TO_AGE = dict(zip(FIVE_NAMES, AGES))

def average_age():
    total_age = sum(AGES)
    count = len(AGES)
    return total_age / count

def fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_fib = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_fib)
    
    return fib_sequence

@lru_cache(maxsize=None)
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones"]

def 