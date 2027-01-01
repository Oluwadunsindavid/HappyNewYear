"""
=========================================================
                  HAPPY NEW YEAR 2027
=========================================================

Project Name: HappyNewYear2027
Description: A simple terminal-based New Year celebration
             application built with Python.

Features:
    - Colourful terminal output
    - Animated welcome message
    - Randomly generated fireworks
    - Cross-platform terminal screen clearing

Author: Akinmuboni Oluwadunsin
Year: 2027

=========================================================
"""

# Import the os module to interact with the operating system.
# We use it to clear the terminal screen.
import os

# Import random to generate randomly selected colours
# and fireworks symbols.
import random

# Import sys to control how text is displayed in the terminal.
# We use sys.stdout.write() to print characters individually.
import sys

# Import the time module to introduce delays between
# animations and printed characters.
import time

# =========================================================
#                  TERMINAL COLOUR SETTINGS
# =========================================================

# ANSI escape codes are special character sequences that
# tell supported terminals how to format displayed text.

# Each colour below represents a different ANSI foreground colour.

COLORS = [
    "\033[91m",  # Red
    "\033[93m",  # Yellow
    "\033[92m",  # Green
    "\033[96m",  # Cyan
    "\033[94m",  # Blue
    "\033[95m",  # Magenta
]

# RESET returns the terminal text formatting to its default
# state after a coloured character or message is displayed.
RESET = "\033[0m"

# BOLD makes the displayed text appear thicker and more visible.
BOLD = "\033[1m"


# =========================================================
#                  CLEAR TERMINAL SCREEN
# =========================================================


def clear_screen():
    """
    Clear the terminal screen.

    Windows uses the 'cls' command, while Linux and macOS
    use the 'clear' command.

    os.name helps us determine which operating system
    the Python program is currently running on.
    """

    # Check the operating system and execute the appropriate
    # terminal command to clear the screen.
    os.system("cls" if os.name == "nt" else "clear")


# =========================================================
#                  FIREWORKS ANIMATION
# =========================================================


def fireworks():
    """
    Display a simple animated fireworks effect.

    Random symbols and colours are selected to create
    a colourful celebration effect in the terminal.
    """

    # These symbols will be randomly selected to represent
    # the fireworks displayed in the terminal.
    symbols = ["*", "+", ".", "✦", "✧", "✨"]

    # Repeat the fireworks animation three times.
    # The underscore (_) means we do not need the loop counter.
    for _ in range(3):
        # Randomly select one colour from the COLORS list.
        # random.choice() returns one item from a sequence.
        color = random.choice(COLORS)

        # Generate a string containing 25 randomly selected
        # fireworks symbols, separated by spaces.
        firework = " ".join(random.choice(symbols) for _ in range(25))

        # Print the generated fireworks using the selected colour.
        # RESET ensures subsequent terminal output uses default styling.
        print(f"{color}{firework}{RESET}")

        # Pause execution for 0.3 seconds before displaying
        # the next fireworks line.
        time.sleep(0.3)


# =========================================================
#                  NEW YEAR WELCOME MESSAGE
# =========================================================


def welcome_message():
    """
    Display the main New Year welcome message.

    Each character is printed individually with a randomly
    selected colour to create a typing animation effect.
    """

    # Store the main welcome message inside a multiline string.
    # Triple quotation marks allow us to preserve line breaks
    # and the ASCII-art box design.
    message = """
╔══════════════════════════════════════╗
║                                      ║
║            HAPPY NEW YEAR!           ║
║                                      ║
║          WELCOME TO 2027!!!          ║
║                                      ║
╚══════════════════════════════════════╝
"""

    # Loop through every individual character in the message.
    for character in message:
        # Select a random colour for the current character.
        color = random.choice(COLORS)

        # sys.stdout.write() prints the character without
        # automatically moving to a new line.
        #
        # The f-string combines the colour, bold formatting,
        # character, and reset code into one output.
        sys.stdout.write(f"{color}{BOLD}{character}{RESET}")

        # Flush the output buffer immediately so the character
        # appears on the screen without waiting for a newline.
        sys.stdout.flush()

        # Wait for 0.025 seconds before printing the next character.
        # This creates the typewriter animation effect.
        time.sleep(0.025)


# =========================================================
#                  MAIN APPLICATION
# =========================================================


def main():
    """
    Main function responsible for running the entire
    HappyNewYear2027 application.

    It controls the order in which the different functions
    are executed.
    """

    # Clear any existing content from the terminal.
    clear_screen()

    # Print two empty lines to create some space at the top.
    print("\n")

    # Display a preparation message before the celebration begins.
    print("       🎆 GETTING READY FOR 2027 🎆")

    # Give the preparation message one second to display.
    time.sleep(1)

    # Clear the terminal again to prepare for the celebration.
    clear_screen()

    # Display the first fireworks animation.
    fireworks()

    # Add some spacing before the main welcome message.
    print("\n")

    # Display the colourful animated New Year welcome message.
    welcome_message()

    # Add some spacing after the welcome message.
    print("\n")

    # Display another fireworks animation to conclude the celebration.
    fireworks()

    # Display a final New Year wish.
    print("\n       Wishing you an amazing year ahead!")

    # Print an empty line for a cleaner terminal appearance.
    print("\n")


# =========================================================
#                  PROGRAM ENTRY POINT
# =========================================================

# This is a standard Python entry-point convention.
#
# __name__ is a special Python variable.
#
# When this file is executed directly, Python assigns
# "__main__" to __name__, and the main() function runs.
#
# However, if this file is imported into another Python file,
# main() will not execute automatically.
#
# This makes the code reusable and prevents unwanted execution
# when another module imports this file.

if __name__ == "__main__":
    main()
