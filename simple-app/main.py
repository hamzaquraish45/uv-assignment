def print_info():
    """Print personal information."""
    print("Name: Sahabazada Hamza Quraish")
    print("PIAIC ID: 257153")

def calculate_fibonacci(n: int) -> list[int]:
    """Calculate the Fibonacci sequence up to n numbers."""
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib

def main():
    """Main function that runs when the script is executed."""
    print("\n=== Simple UV Application ===\n")
    print_info()
    print("\nFunctionality Demo - Fibonacci Calculator:")
    sequence = calculate_fibonacci(10)
    print(f"First 10 Fibonacci numbers: {sequence}")

if __name__ == "__main__":
    main()
