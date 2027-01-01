#  ============================================= #

# Topic 01: Variables and Data Types

# Problem 01 – Personal Information Analyzer

# Objective: Practise variables, Python data types, type() and basic type conversion.

"""
Problem statement
Write a Python program that stores personal and professional information in different variables and
displays their values along with their data types.

Requirements
Step 1: Declare variables

Create the following variables:
Variable	            Data type	Example
name	                String      "Muskan"
age	                    Integer	       25
experience	            Float	      1.5
is_python_developer	    Boolean	     True
monthly_salary	        Integer	     35000

You can use your own information or fictional values.

Step 2: Display variable values

Print all five variables with meaningful labels.

Step 3: Display their data types

Use Python's type() function to display the data type of every variable.

Step 4: Perform type conversion
- Convert age from integer to string.
- Convert monthly_salary from integer to float.
Step 5: Verify conversions

Print the converted values and their new data types.
"""

print("============ Personal Information ============")

name = "Alex"
print("Name:", name)
print("Data Type:", type(name))

age = 24
print("Age:", age)
print("Data Type:", type(age))

experience = 2.5
print("Experience:", experience)
print("Data Type:", type(experience))

is_python_dev = True
print("Python Developer:", is_python_dev)
print("Data Type:", type(is_python_dev))

monthly_salary = 30000
print("Monthly Salary:", monthly_salary)
print("Data Type:", type(monthly_salary))

print("============ TYPE CONVERSION ============")

new_age = str(age)
print("Age after conversion:", new_age)
print("New Data Type:", type(new_age))

new_monthly_salary = float(monthly_salary)
print("Salary after conversion:", new_monthly_salary)
print("New Data Type:", type(new_monthly_salary))

"""
Output of the gievn problem statement:

============ Personal Information ============
Name: Alex
Data Type: <class 'str'>
Age: 24
Data Type: <class 'int'>
Experience: 2.5
Data Type: <class 'float'>
Python Developer: True
Data Type: <class 'bool'>
Monthly Salary: 30000
Data Type: <class 'int'>
============ TYPE CONVERSION ============
Age after conversion: 24
New Data Type: <class 'str'>
Salary after conversion: 30000.0
New Data Type: <class 'float'>

"""

# ==============================================