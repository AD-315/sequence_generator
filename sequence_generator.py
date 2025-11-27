"""
Arithmetic and Geometric Sequence Generator
============================================
This program generates arithmetic and geometric sequences based on user input.
It calculates and displays the sequence terms along with their sum (for arithmetic)
or sum/product (for geometric sequences).

"""


def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence.
    
    An arithmetic sequence is a sequence where each term after the first
    is obtained by adding a constant (common difference) to the previous term.
    Formula: a_n = a_1 + (n-1) * d
    
    Args:
        first_term: The first term of the sequence (a_1)
        common_difference: The constant difference between consecutive terms (d)
        num_terms: The number of terms to generate (n)
    
    Returns:
        A list containing the arithmetic sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + i * common_difference
        sequence.append(term)
    return sequence


def calculate_arithmetic_sum(first_term, last_term, num_terms):
    """
    Calculate the sum of an arithmetic sequence using the formula:
    S_n = n/2 * (a_1 + a_n)
    
    Args:
        first_term: The first term of the sequence
        last_term: The last term of the sequence
        num_terms: The number of terms
    
    Returns:
        The sum of the arithmetic sequence
    """
    return num_terms * (first_term + last_term) / 2


def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence.
    
    A geometric sequence is a sequence where each term after the first
    is obtained by multiplying the previous term by a constant (common ratio).
    Formula: a_n = a_1 * r^(n-1)
    
    Args:
        first_term: The first term of the sequence (a_1)
        common_ratio: The constant ratio between consecutive terms (r)
        num_terms: The number of terms to generate (n)
    
    Returns:
        A list containing the geometric sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence


def calculate_geometric_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric sequence.
    Formula: S_n = a_1 * (1 - r^n) / (1 - r) when r != 1
             S_n = a_1 * n when r = 1
    
    Args:
        first_term: The first term of the sequence
        common_ratio: The common ratio
        num_terms: The number of terms
    
    Returns:
        The sum of the geometric sequence
    """
    if common_ratio == 1:
        return first_term * num_terms
    else:
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)


def calculate_geometric_product(sequence):
    """
    Calculate the product of all terms in a geometric sequence.
    
    Args:
        sequence: A list of terms in the geometric sequence
    
    Returns:
        The product of all terms
    """
    product = 1
    for term in sequence:
        product *= term
    return product


def get_float_input(prompt):
    """
    Get a valid float input from the user.
    
    Args:
        prompt: The message to display to the user
    
    Returns:
        A valid float number entered by the user
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_int_input(prompt):
    """
    Get a valid positive integer input from the user.
    
    Args:
        prompt: The message to display to the user
    
    Returns:
        A valid positive integer entered by the user
    """
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive integer.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def arithmetic_sequence_menu():
    """
    Handle the arithmetic sequence generation workflow.
    Prompts user for inputs and displays the generated sequence with its sum.
    """
    print("\n" + "=" * 50)
    print("ARITHMETIC SEQUENCE GENERATOR")
    print("=" * 50)
    print("Formula: a_n = a_1 + (n-1) * d")
    print("-" * 50)
    
    first_term = get_float_input("Enter the first term (a_1): ")
    common_diff = get_float_input("Enter the common difference (d): ")
    num_terms = get_int_input("Enter the number of terms (n): ")
    
    sequence = generate_arithmetic_sequence(first_term, common_diff, num_terms)
    sequence_sum = calculate_arithmetic_sum(first_term, sequence[-1], num_terms)
    
    print("\n" + "-" * 50)
    print("RESULTS:")
    print("-" * 50)
    print(f"Sequence: {', '.join(map(str, sequence))}")
    print(f"Number of terms: {num_terms}")
    print(f"Sum of sequence: {sequence_sum}")
    print("=" * 50)


def geometric_sequence_menu():
    """
    Handle the geometric sequence generation workflow.
    Prompts user for inputs and displays the generated sequence with its sum and product.
    """
    print("\n" + "=" * 50)
    print("GEOMETRIC SEQUENCE GENERATOR")
    print("=" * 50)
    print("Formula: a_n = a_1 * r^(n-1)")
    print("-" * 50)
    
    first_term = get_float_input("Enter the first term (a_1): ")
    common_ratio = get_float_input("Enter the common ratio (r): ")
    num_terms = get_int_input("Enter the number of terms (n): ")
    
    sequence = generate_geometric_sequence(first_term, common_ratio, num_terms)
    sequence_sum = calculate_geometric_sum(first_term, common_ratio, num_terms)
    sequence_product = calculate_geometric_product(sequence)
    
    print("\n" + "-" * 50)
    print("RESULTS:")
    print("-" * 50)
    print(f"Sequence: {', '.join(map(str, sequence))}")
    print(f"Number of terms: {num_terms}")
    print(f"Sum of sequence: {sequence_sum}")
    print(f"Product of sequence: {sequence_product}")
    print("=" * 50)


def display_main_menu():
    """
    Display the main menu options for the sequence generator.
    """
    print("\n" + "=" * 50)
    print("       SEQUENCE GENERATOR - MAIN MENU")
    print("=" * 50)
    print("  1. Generate Arithmetic Sequence")
    print("  2. Generate Geometric Sequence")
    print("  3. Exit")
    print("=" * 50)


def main():
    """
    Main function to run the combined sequence generator program.
    Provides a menu-driven interface for users to select and generate sequences.
    """
    print("\n" + "*" * 50)
    print("*   ARITHMETIC & GEOMETRIC SEQUENCE GENERATOR   *")
    print("*" * 50)
    print("\nWelcome! This program generates arithmetic and")
    print("geometric sequences based on your input.")
    
    while True:
        display_main_menu()
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            arithmetic_sequence_menu()
        elif choice == '2':
            geometric_sequence_menu()
        elif choice == '3':
            print("\nThank you for using the Sequence Generator!")
            print("Goodbye!\n")
            break
        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")


# Entry point of the program
if __name__ == "__main__":
    main()