#!/usr/bin/env python3
"""
Simple Command-Line Calculator
A basic calculator with arithmetic operations and error handling.
"""

import sys
import operator

class Calculator:
    """A simple calculator class with basic arithmetic operations."""
    
    def __init__(self):
        """Initialize the calculator with available operations."""
        self.operations = {
            '+': operator.add,
            '-': operator.sub,
            '*': operator.mul,
            '/': operator.truediv,
            '//': operator.floordiv,
            '%': operator.mod,
            '**': operator.pow
        }
    
    def display_menu(self):
        """Display the calculator menu and available operations."""
        print("\n" + "="*50)
        print("         SIMPLE COMMAND-LINE CALCULATOR")
        print("="*50)
        print("Available operations:")
        print("  +  : Addition")
        print("  -  : Subtraction")
        print("  *  : Multiplication")
        print("  /  : Division")
        print("  // : Floor Division")
        print("  %  : Modulus")
        print("  ** : Exponentiation")
        print("  q  : Quit")
        print("="*50)
    
    def get_number(self, prompt):
        """
        Get a valid number from user input.
        
        Args:
            prompt (str): The prompt message to display
            
        Returns:
            float: The validated number
            
        Raises:
            ValueError: If input is not a valid number
        """
        while True:
            try:
                user_input = input(prompt).strip()
                if user_input.lower() == 'q':
                    return None
                return float(user_input)
            except ValueError:
                print("Error: Please enter a valid number or 'q' to quit.")
    
    def get_operation(self):
        """
        Get a valid operation from user input.
        
        Returns:
            str: The validated operation symbol
            None: If user wants to quit
        """
        while True:
            operation = input("Enter operation (+, -, *, /, //, %, **) or 'q' to quit: ").strip()
            
            if operation.lower() == 'q':
                return None
            
            if operation in self.operations:
                return operation
            else:
                print(f"Error: '{operation}' is not a valid operation.")
                print("Valid operations are: " + ", ".join(self.operations.keys()))
    
    def calculate(self, num1, operation, num2):
        """
        Perform the calculation with error handling.
        
        Args:
            num1 (float): First number
            operation (str): Operation symbol
            num2 (float): Second number
            
        Returns:
            float: Result of the calculation
            
        Raises:
            ZeroDivisionError: For division by zero
            ValueError: For invalid operations
        """
        try:
            if operation in ['/', '//', '%'] and num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero!")
            
            result = self.operations[operation](num1, num2)
            return result
        
        except ZeroDivisionError as e:
            raise ZeroDivisionError(str(e))
        except OverflowError:
            raise OverflowError("Result is too large to calculate!")
        except Exception as e:
            raise ValueError(f"Calculation error: {str(e)}")
    
    def format_result(self, num1, operation, num2, result):
        """
        Format and display the calculation result.
        
        Args:
            num1 (float): First number
            operation (str): Operation symbol
            num2 (float): Second number
            result (float): Calculation result
        """
        # Format numbers to remove unnecessary decimal places
        def format_number(num):
            if num == int(num):
                return str(int(num))
            else:
                return f"{num:.10g}"  # Use general format to avoid long decimals
        
        formatted_num1 = format_number(num1)
        formatted_num2 = format_number(num2)
        formatted_result = format_number(result)
        
        print(f"\nResult: {formatted_num1} {operation} {formatted_num2} = {formatted_result}")
    
    def run(self):
        """Main calculator loop."""
        print("Welcome to the Simple Command-Line Calculator!")
        
        while True:
            try:
                self.display_menu()
                
                # Get first number
                num1 = self.get_number("Enter first number (or 'q' to quit): ")
                if num1 is None:
                    break
                
                # Get operation
                operation = self.get_operation()
                if operation is None:
                    break
                
                # Get second number
                num2 = self.get_number("Enter second number (or 'q' to quit): ")
                if num2 is None:
                    break
                
                # Perform calculation
                result = self.calculate(num1, operation, num2)
                
                # Display result
                self.format_result(num1, operation, num2, result)
                
                # Ask if user wants to continue
                print("\nPress Enter to continue or 'q' to quit...")
                user_choice = input().strip().lower()
                if user_choice == 'q':
                    break
                
            except (ZeroDivisionError, ValueError, OverflowError) as e:
                print(f"\nError: {e}")
                print("Please try again with valid input.")
            
            except KeyboardInterrupt:
                print("\n\nCalculator interrupted by user.")
                break
            
            except Exception as e:
                print(f"\nUnexpected error: {e}")
                print("Please try again.")
        
        print("\nThank you for using the Simple Command-Line Calculator!")
        print("Goodbye!")


def main():
    """Main function to run the calculator."""
    try:
        calculator = Calculator()
        calculator.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
