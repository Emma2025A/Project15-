try:
    age_input = input("Please enter your age: ")
    age = int(age_input)
    # If successful, check if even or odd
    if age % 2 == 0:
        print(f"{age} is an even number.")
    else:
        print(f"{age} is an odd number.")
except ValueError:
    # Handle the error if input is not an integer
    print("Error: Please enter a valid whole number for age.")
finally:
    print("Error handling prevents untidy dilemas embedded within code!\n\tNo error can escape me! \t # Mwh ha ha ha!")