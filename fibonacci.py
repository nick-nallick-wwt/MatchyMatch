"""
Fibonacci Sequence Calculator

This module provides functions to calculate Fibonacci sequences iteratively.
"""


def fibonacci(n):
    """
    Calculate the Fibonacci sequence up to n terms iteratively.
    
    Args:
        n (int): The number of Fibonacci terms to generate.
        
    Returns:
        list: A list containing the first n Fibonacci numbers.
        
    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("Number of terms must be non-negative")
    
    if n == 0:
        return []
    elif n == 1:
        return [0]
    
    # Initialize the sequence with the first two terms
    fib_sequence = [0, 1]
    
    # Generate the remaining terms iteratively
    for i in range(2, n):
        next_term = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_term)
    
    return fib_sequence


def fibonacci_nth(n):
    """
    Calculate the nth Fibonacci number iteratively.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed).
        
    Returns:
        int: The nth Fibonacci number.
        
    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("Position must be non-negative")
    
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    # Start with the first two Fibonacci numbers
    prev, curr = 0, 1
    
    # Iterate to calculate the nth number
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    
    return curr


def main():
    """Main function to demonstrate Fibonacci calculations."""
    print("=" * 50)
    print("Fibonacci Sequence Calculator")
    print("=" * 50)
    
    # Example 1: Generate first 10 Fibonacci numbers
    print("\nExample 1: First 10 Fibonacci numbers")
    print("-" * 50)
    fib_10 = fibonacci(10)
    print(f"fibonacci(10) = {fib_10}")
    
    # Example 2: Generate first 15 Fibonacci numbers
    print("\nExample 2: First 15 Fibonacci numbers")
    print("-" * 50)
    fib_15 = fibonacci(15)
    print(f"fibonacci(15) = {fib_15}")
    
    # Example 3: Get specific Fibonacci numbers
    print("\nExample 3: Specific Fibonacci numbers (nth term)")
    print("-" * 50)
    for n in [0, 1, 5, 10, 20]:
        result = fibonacci_nth(n)
        print(f"The {n}th Fibonacci number is: {result}")
    
    # Example 4: Interactive input
    print("\nExample 4: Interactive calculation")
    print("-" * 50)
    try:
        user_input = int(input("Enter the number of Fibonacci terms to generate: "))
        result = fibonacci(user_input)
        print(f"Fibonacci sequence ({user_input} terms): {result}")
        
        if user_input > 0:
            print(f"Sum of sequence: {sum(result)}")
            print(f"Last term: {result[-1]}")
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
