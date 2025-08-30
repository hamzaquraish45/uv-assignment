"""Main module for the packaged application."""
import random
from typing import List, Tuple

def print_info():
    """Print personal information."""
    print("Name: Sahabazada Hamza Quraish")
    print("PIAIC ID: 257153")

def generate_random_colors(n: int) -> List[Tuple[int, int, int]]:
    """Generate n random RGB colors."""
    return [(random.randint(0, 255),
             random.randint(0, 255),
             random.randint(0, 255)) for _ in range(n)]

def main():
    """Main function that runs when the package is executed."""
    print("\n=== Packaged UV Application ===\n")
    print_info()
    print("\nFunctionality Demo - Random Color Generator:")
    colors = generate_random_colors(5)
    print("Generated 5 random RGB colors:")
    for i, color in enumerate(colors, 1):
        print(f"Color {i}: RGB{color}")

if __name__ == "__main__":
    main()
