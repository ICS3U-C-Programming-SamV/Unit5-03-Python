#!/usr/bin/env python3
# Created by: Sam Vergara
# Date: December 9th 2026
# This program takes an Ontario rubric level and returns the middle percentage mark.


def calc_mark(level):
    # Initialize variable to store the result
    percentage = -1

    # Determine the middle percentage mark
    if level == "4+":
        percentage = 97
    elif level == "4":
        percentage = 90
    elif level == "4-":
        percentage = 85
    elif level == "3+":
        percentage = 78
    elif level == "3":
        percentage = 75
    elif level == "3-":
        percentage = 70
    elif level == "2+":
        percentage = 68
    elif level == "2":
        percentage = 65
    elif level == "2-":
        percentage = 61
    elif level == "1+":
        percentage = 58
    elif level == "1":
        percentage = 55
    elif level == "1-":
        percentage = 51
    elif level == "R":
        percentage = 30
    else:
        percentage = -1

    # Single return statement at the end of the function
    return percentage


def main():
    # Get user input
    user_level = input("Enter the level you received (ex., 4+, 3, 2-, R): ")

    # Call the function
    calculated_mark = calc_mark(user_level)

    # Display output
    if calculated_mark == -1:
        print(f"'{user_level}' is not a valid level.")
    else:
        print(f"Level {user_level} has a middle percentage mark of {calculated_mark}%.")


if __name__ == "__main__":
    main()
