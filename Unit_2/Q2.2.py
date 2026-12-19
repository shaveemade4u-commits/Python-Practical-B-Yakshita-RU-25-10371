# Name: B Yakshita
# ERP Number: RU-25-10371
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if len(values) == 0:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    global operation_count
    operation_count += 1
    print("Hello,", name)

def show_details(name, course):
    global operation_count
    operation_count += 1
    print("Name:", name, "| Course:", course)

def transform(numbers, discount=10):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * (100-discount) / 100, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return clean, evens, discounted, squared

while True:
    print("\n--- RECURSIVE TOOLKIT ---")
    print("1. Fibonacci sequence")
    print("2. Factorial")
    print("3. Recursive list sum")
    print("4. Recursive binary search")
    print("5. Function arguments and scope")
    print("6. Data transformation pipeline")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("How many terms? "))
        if n < 0 or n > 20:
            print("Enter a number from 0 to 20.")
        else:
            print([fibonacci(i) for i in range(n)])
    elif choice == "2":
        n = int(input("Enter a non-negative integer (0 to 20): "))
        if 0 <= n <= 20:
            print("Factorial:", factorial(n))
        else:
            print("Invalid number.")
    elif choice == "3":
        nums = list(map(int, input("Enter integers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(nums))
    elif choice == "4":
        nums = sorted(map(int, input("Enter integers separated by spaces: ").split()))
        target = int(input("Enter value to search: "))
        print("Sorted list:", nums)
        print("Index:", recursive_binary_search(nums, target, 0, len(nums)-1))
    elif choice == "5":
        greet()
        show_details(course="Python", name=input("Enter your name: "))
        print("Global operation count:", operation_count)
    elif choice == "6":
        nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
        discount = float(input("Enter discount percentage: "))
        clean, evens, discounted, squared = transform(nums, discount)
        print("After removing negatives:", clean)
        print("Even numbers:", evens)
        print("Discounted even values:", discounted)
        print("Squared even values:", squared)
    elif choice == "0":
        print("Exiting toolkit.")
        break
    else:
        print("Invalid choice. Try again.")
