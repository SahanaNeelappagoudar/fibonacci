import sys

def fib_sum(n):
    a, b = 0, 1
    total = 0

    for _ in range(n):
        total += a
        a, b = b, a + b

    return total

def main():
    if len(sys.argv) < 2:
        print("Error: Please provide a number. Example: python fib.py 6")
        return

    try:
        n = int(sys.argv[1])
    except ValueError:
        print("Error: Input must be an integer.")
        return

    total = fib_sum(n)
    print("Sum of first", n, "Fibonacci numbers is:", total)

if __name__ == "__main__":
    main()