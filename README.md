<div align="center">

# 📊✨ Data Analyzer and Transformer ✨📊

### 🐍 A Menu-Driven Python Project 🐍

</div>

A menu-driven Python program that performs various data analysis and transformation operations on 1D arrays (lists). This project demonstrates key Python concepts including built-in functions, user-defined functions, recursion, lambda expressions, and more.

**Repository:** https://github.com/priyal-24/Functional-Treat

---

## Project Overview

This project allows users to input a dataset and perform multiple operations on it through an interactive console-based menu. Users can view summary statistics, sort data, filter values, calculate factorials, and view dataset statistics.

---

## Features

- **Input Data** – Accept a 1D list of integers from the user.
- **Data Summary** – Display total elements, minimum, maximum, sum, and average using built-in functions.
- **Factorial Calculation** – Calculate the factorial of a number using recursion.
- **Filter Data** – Filter values based on a threshold using a lambda function.
- **Sort Data** – Sort dataset in ascending or descending order.
- **Dataset Statistics** – Display multiple statistics (min, max, sum, average) using a function that returns multiple values.
- **Exit** – Cleanly exit the program.

---

## Python Concepts Demonstrated

| Concept | Where It's Used |
|---------|----------------|
| Built-in Functions | `len()`, `sum()`, `min()`, `max()` in `display_data_summary()` |
| User-Defined Functions (UDF) | All modular functions |
| `*args` | `collect_values(*args)` |
| `**kwargs` | `print_characteristics(**kwargs)` |
| `__doc__` | Every function has a docstring |
| Recursion | `factorial(n)` |
| Lambda Function | `filter_by_threshold()` using `filter(lambda x: ...)` |
| `global` Keyword | `update_global_summary()` |
| Multiple Return Values | `dataset_statistics()` returns min, max, sum, average |
| Sorting Collections | `sort()` for in-place sorting on 1D list |

---

## Technologies Used

- **Language:** Python 3.x
- **No external libraries required** – uses only Python built-in features.

---

## How to Run

1. Make sure you have Python 3 installed on your system.
   ```bash
   python --version
Clone this repository:
git clone https://github.com/priyal-24/Functional-Treat.git
Navigate into the project folder:
cd Functional-Treat
Run the program:
python PR-4.py
Project Structure
Functional-Treat/
│
├── PR-4.py
├── Project_Demonstration_Priyal_Patel.mp4
├── output.png
└── README.md
Project Demonstration Video
The complete project explanation and execution video is available in this repository.

📹 Project_Demonstration_Priyal_Patel.mp4
The complete project explanation and execution video is available in this repository.
📹 [▶️ Click here to watch the Project Demonstration Video](./Project_Demonstration_Priyal_Patel.mp4)

Program Output
Below is a screenshot of the program's output:
[Program Output Screenshot](./output.png)

Example Console Interaction
Welcome to the Data Analyzer and Transformer Program

Main Menu:
1. Input Data
2. Display Data Summary (Built-in Functions)
3. Calculate Factorial (Recursion)
4. Filter Data by Threshold (Lambda Function)
5. Sort Data
6. Display Dataset Statistics (Return Multiple Values)
7. Exit Program
Please enter your choice: 1

Enter data for a 1D array (separated by spaces):
34 12 56 78 43 21 90
Data has been stored successfully!
Step: Display Data Summary
Please enter your choice: 2
Data Summary:
- Total elements: 7
- Minimum value: 12
- Maximum value: 90
- Sum of all values: 334
- Average value: 47.71
Step: Calculate Factorial
Please enter your choice: 3
Enter a number to calculate its factorial: 5
Factorial of 5 is: 120
Step: Filter Data by Threshold
Please enter your choice: 4
Enter a threshold value to filter out data above this value:
50
Filtered Data (values >= 50):
56, 78, 90
Step: Sort Data
Please enter your choice: 5
Choose sorting option:
1. Ascending
2. Descending
Enter your choice: 1
Sorted Data in Ascending Order:
12, 21, 34, 43, 56, 78, 90
Step: Dataset Statistics
Please enter your choice: 6
Dataset Statistics:
- Minimum value: 12
- Maximum value: 90
- Sum of all values: 334
- Average value: 47.71
Step: Exit
Please enter your choice: 7
Thank you for using the Data Analyzer and Transformer Program. Goodbye!
Assumptions
The dataset consists of integer values entered by the user (separated by spaces).
User will input data (Option 1) before selecting options that operate on it (2–6).
Factorial input is a non-negative integer.
Threshold value in filter operation is an integer.
Average value is rounded to 2 decimal places.
Author
Priyal
GitHub: @priyal-24
Subject: Python – Data Science
Practical: Functional Treat

License
This project is created for academic purposes as part of coursework. Not for commercial use.