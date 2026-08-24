# 🎓 Student Personal Information Program

A simple **Python beginner project** that collects personal information from a user, stores the values in variables, displays their data types and memory addresses, and calculates an approximate birth year from their age.

## 📌 Project Description

This project is created to practice basic Python concepts such as:

* User input using `input()`
* Type conversion using `int()` and `float()`
* Variables
* String formatting using **f-strings**
* `type()` function
* `id()` function
* Basic arithmetic operations
* Working with personal information

## 🚀 Features

The program asks the user for:

* Welcome name
* Full name
* Age
* Gender
* Height
* Favourite number

After collecting the information, the program displays:

* Entered values
* Data type of each value
* Memory address using `id()`
* Approximate birth year based on the entered age

## 🛠️ Technologies Used

* **Python 3**

## 📂 Project Structure

```text
student-personal-information/
│
├── student.py
└── README.md
```

## ▶️ How to Run

### 1. Install Python

Make sure Python 3 is installed on your computer.

Check your Python version:

```bash
python --version
```

### 2. Clone the Repository

```bash
git clone <your-repository-url>
```

### 3. Open the Project

```bash
cd student-personal-information
```

### 4. Run the Program

```bash
python student.py
```

## 💻 Example

```text
ENTER YOUR NAME FIRST FOR PERSONAL INFORMATION
Sanjay

hello Sanjay

please enter your personal information as asked

enter your full name..
Sanjay Kushwaha

enter your age
21

enter your gender
Male

enter your height
5.8

enter your fav number
7

here all your data

name is : Sanjay Kushwaha type: <class 'str'> address:...

age is : 21 type: <class 'int'> address:...

gender is : Male type: <class 'str'> address:...

height is : 7 type: <class 'int'> address:...

favnumber is : 7 type: <class 'int'> address:...

birth date is : 2005 type: <class 'int'> address:...

thank you for giving your personal information to us...
```

## 📚 Python Concepts Practiced

### `input()`

Used to take information from the user.

```python
name = input()
```

### Type Conversion

Converts input into the required data type.

```python
age = int(input())
height = float(input())
```

### `type()`

Used to find the data type of a variable.

```python
type(age)
```

### `id()`

Returns the identity/memory address associated with an object during its lifetime.

```python
id(age)
```

### f-String

Used to display variables together with text.

```python
print(f"name is : {name} type: {type(name)} address:{id(name)}")
```

### Arithmetic Operation

The program calculates an approximate birth year:

```python
current_year = 2026
date = current_year - age
```

## ⚠️ Important Note

In the current program, `height` is first used to store the user's height:

```python
height = float(input())
```

but later it is overwritten with the favourite number:

```python
height = int(input())
```

Therefore, the favourite number should have its own variable:

```python
fav_number = int(input())
```

Then display it separately:

```python
print(f"favnumber is : {fav_number} type: {type(fav_number)} address:{id(fav_number)}")
```

This makes the program easier to understand and prevents the height value from being lost.

## 🎯 Learning Objective

The main objective of this project is to understand the fundamentals of Python programming and learn how to:

1. Take user input.
2. Store data in variables.
3. Convert data into different types.
4. Display information using f-strings.
5. Check variable data types.
6. Understand object identity using `id()`.
7. Perform basic calculations.

## 👨‍💻 Author

**Sanjay Kushwaha**

Beginner Python Programming Project.

## ⭐ Future Improvements

Possible improvements for this project:

* Add input validation.
* Store student information in a dictionary.
* Store multiple students in a list.
* Add update and delete functionality.
* Add a menu-driven system.
* Save student data to a file.
* Create a proper Student Management System.

---

⭐ **If you found this project useful, consider giving the repository a star!**
