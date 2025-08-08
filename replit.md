# Simple Command-Line Calculator

## Overview

This is a basic command-line calculator application built in pure Python that provides essential arithmetic operations. The project demonstrates clean Python programming practices with proper error handling, user-friendly interface design, and object-oriented programming principles. It serves as a simple utility for performing mathematical calculations directly from the terminal without requiring any external dependencies.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Application Structure
- **Single-file architecture**: The entire application is contained in `calculator.py`, making it lightweight and easy to distribute
- **Object-oriented design**: Uses a `Calculator` class to encapsulate functionality and maintain clean separation of concerns
- **Standard library only**: No external dependencies, ensuring maximum portability and minimal setup requirements

### Core Components
- **Calculator class**: Central component that manages operations and user interactions
- **Operations mapping**: Uses Python's `operator` module for consistent and reliable arithmetic operations
- **Menu system**: Provides clear visual interface with formatted output for better user experience
- **Input validation**: Robust error handling for invalid inputs, division by zero, and overflow conditions

### User Interface Design
- **Interactive CLI**: Continuous operation loop allowing multiple calculations without restarting
- **Clear prompts**: Intuitive input prompts guide users through the calculation process
- **Graceful exit**: Simple 'q' command allows users to quit at any time
- **Formatted output**: Clean display of calculations and results with visual separators

### Error Handling Strategy
- **Input validation**: Protects against non-numeric inputs and invalid operations
- **Mathematical errors**: Handles division by zero and overflow conditions gracefully
- **User feedback**: Provides clear error messages without crashing the application
- **Recovery mechanisms**: Allows users to continue using the calculator after errors

## External Dependencies

### Runtime Dependencies
- **Python 3.x**: Standard Python interpreter (no specific version requirements)
- **Standard library modules**:
  - `sys`: For system-specific parameters and functions
  - `operator`: For reliable arithmetic operations implementation

### Development Dependencies
- No build tools, package managers, or development frameworks required
- No database connections or external APIs
- No configuration files or environment variables needed
- Self-contained application with zero external service dependencies