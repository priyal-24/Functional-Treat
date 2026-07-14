
dataset_summary = {"total_values": 0, "overall_mean": 0}
data_1d = []



def display_data_summary():
    """Displays basic statistics using built-in functions."""
    print("Data Summary:")
    print(f"- Total elements: {len(data_1d)}")
    print(f"- Minimum value: {min(data_1d)}")
    print(f"- Maximum value: {max(data_1d)}")
    print(f"- Sum of all values: {sum(data_1d)}")
    print(f"- Average value: {round(sum(data_1d) / len(data_1d), 2)}")



def print_characteristics(**kwargs):
    """Prints dataset characteristics using **kwargs."""
    for key, value in kwargs.items():
        print(f"- {key}: {value}")



def collect_values(*args):
    """Accepts multiple values using *args and returns them as a list."""
    return list(args)



def factorial(n):
    """Recursively calculates the factorial of a number."""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)



def filter_by_threshold(numbers, threshold):
    """Filters values using a lambda function."""
    return list(filter(lambda x: x >= threshold, numbers))



def update_global_summary():
    """Updates global dataset summary variable."""
    global dataset_summary
    dataset_summary["total_values"] = len(data_1d)
    dataset_summary["overall_mean"] = round(sum(data_1d) / len(data_1d), 2)



def dataset_statistics(numbers):
    """Returns minimum, maximum, sum and average values."""
    return min(numbers), max(numbers), sum(numbers), round(sum(numbers) / len(numbers), 2)



def input_data():
    """Takes 1D array input from the user."""
    global data_1d
    raw = input("Enter data for a 1D array (separated by spaces):\n")
    data_1d = [int(x) for x in raw.split()]
    print("Data has been stored successfully!")



def sort_data():
    """Sorts the 1D list in ascending or descending order."""
    print("Choose sorting option:")
    print("1. Ascending")
    print("2. Descending")
    ch = input("Enter your choice: ")
    if ch == "1":
        data_1d.sort()
        print("Sorted Data in Ascending Order:")
    else:
        data_1d.sort(reverse=True)
        print("Sorted Data in Descending Order:")
    print(", ".join(map(str, data_1d)))



def main():
    """Main menu driver function."""
    print("Welcome to the Data Analyzer and Transformer Program")
    print()
    while True:
        print("Main Menu:")
        print("1. Input Data")
        print("2. Display Data Summary (Built-in Functions)")
        print("3. Calculate Factorial (Recursion)")
        print("4. Filter Data by Threshold (Lambda Function)")
        print("5. Sort Data")
        print("6. Display Dataset Statistics (Return Multiple Values)")
        print("7. Exit Program")
        choice = input("Please enter your choice: ")

        if choice == "1":
            input_data()
        elif choice == "2":
            display_data_summary()
        elif choice == "3":
            num = int(input("Enter a number to calculate its factorial: "))
            print(f"Factorial of {num} is: {factorial(num)}")
        elif choice == "4":
            th = int(input("Enter a threshold value to filter out data above this value:\n"))
            result = filter_by_threshold(data_1d, th)
            print(f"Filtered Data (values >= {th}):")
            print(", ".join(map(str, result)))
        elif choice == "5":
            sort_data()
        elif choice == "6":
            mn, mx, total, avg = dataset_statistics(data_1d)
            print("Dataset Statistics:")
            print(f"- Minimum value: {mn}")
            print(f"- Maximum value: {mx}")
            print(f"- Sum of all values: {total}")
            print(f"- Average value: {avg}")
        elif choice == "7":
            print("Thank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break


if __name__ == "__main__":
    main()