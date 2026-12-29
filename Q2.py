# Write a lambda function using Filter() which accepts a list of numbers and returns List of Even Numbers 

CheckEvenNO = lambda No : (No % 2==0)

def main():
    Data = [1,2,3,4,5,6,7,8]
    print("Input Data :",Data)
    FData = list(filter(CheckEvenNO,Data))

    print("Even Numbers :",FData)

if __name__ == "__main__":
    main()