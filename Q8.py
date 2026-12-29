# Write a lambda function using filter() which accepts a list of Numbers Divisible by Both 3 and 5 

CheckDivisible = lambda No: (No % 3 == 0 and No % 5 == 0)

def main():
    Data = [10, 15, 20, 30, 45, 50, 60, 70]

    print("Input Data:", Data)
    FData = list(filter(CheckDivisible, Data))
    print("Numbers Divisible by Both 3 and 5:", FData)

if __name__ == "__main__":
    main()