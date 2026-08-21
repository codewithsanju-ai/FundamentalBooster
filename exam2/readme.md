Pattern Generator and Number Analyzer

A simple Python console program that can generate star patterns and analyze numbers. This project is designed for beginners to practice Python basics such as loops, conditions, input, and match-case.

Features
⭐ Generate a right-angled star pattern.
🔢 Check whether numbers are even or odd.
➕ Calculate the sum of numbers in a given range.
📋 Simple menu-based interface.
🐍 Uses Python match-case.
Requirements
Python 3.10 or newer
A terminal or command prompt

Check your Python version:

python --version

How to Run
Save the program as:
pattern_generator.py


Open a terminal in the project folder.

Run:

python pattern_generator.py

Menu

When the program starts, it displays:

Welcome to the Pattern Generator and Number Analyzer

Select the option:
1. Generate a pattern
2. Analyze a number
3. Exit

Option 1: Generate a Pattern

Select 1 and enter the number of lines.

Example:

Enter the choice: 1
Enter the line for print the star: 5


Output:

*
* *
* * *
* * * *
* * * * *


The program uses nested for loops to generate the star pattern.

Option 2: Analyze Numbers

Select 2 and enter the starting and ending numbers.

Example:

Enter the choice: 2
Enter the start number: 1
Enter the last number: 5


Output:

1 is a odd number
2 is a even number
3 is a odd number
4 is a even number
5 is a odd number
sum of all number is 15


The program checks every number using the modulo operator % and calculates the total sum.

Concepts Used

This project demonstrates:

print() and input()
Variables
int() type conversion
match-case
for loops
Nested loops
if-else
range()
Modulo operator %
f-strings
Basic arithmetic
Project Structure
Pattern-Generator/
│
├── pattern_generator.py
└── README.md

Future Improvements

Some possible improvements are:

Add input validation.
Add a continuous menu loop.
Add more pattern types.
Add prime number checking.
Calculate average, maximum, and minimum.
Add a proper exit option.
Learning Purpose

This project is created for learning and practicing basic Python programming. It is especially useful for beginners learning loops, conditions, and menu-driven programs.

License

This project is free to use for educational and learning purposes.