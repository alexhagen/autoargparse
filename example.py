#!/usr/bin/env python3
"""Example usage of the autoarg package."""

from typing import List, Optional
from autoarg import autoarg


def greet(name: str, age: int, greeting: str = "Hello"):
    """Greet a person.
    
    Args:
        name: Person's name
        age: Person's age
        greeting: Greeting message to use
    """
    print(f"{greeting} {name}, you are {age} years old!")


def process_files(files: List[str], output: str, verbose: bool = False):
    """Process multiple files.
    
    Args:
        files: List of file paths to process
        output: Output file path
        verbose: Enable verbose output
    """
    if verbose:
        print(f"Processing {len(files)} files...")
    print(f"Files: {', '.join(files)}")
    print(f"Output: {output}")


if __name__ == "__main__":
    # Example 1: Single function CLI
    # Uncomment to test:
    # cli = autoarg(greet)
    # cli()
    
    # Example 2: Multi-command CLI
    cli = autoarg([greet, process_files])
    cli()
