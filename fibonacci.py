def fib_sum(n: int) -> int:
    
    a, b = 0, 1
    total = 0
    for i in range(n):
        total += a         
        print(a, end=' ' if i < n - 1 else '\n')
        a, b = b, a + b
    return total

def main() -> None:
    n = int(input("Enter n: "))
    if n < 0:
        print("Please give a non‑negative integer.")
        return
    print(f"First {n} Fibonacci numbers:")
    s = fib_sum(n)
    print(f"Sum: {s}")

if __name__ == "__main__":
    main()