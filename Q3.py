## Write a lambda function using Filter() which accepts a list of numbers and returns List of Odd Numbers 


CheckOddNo = lambda No : No % 2!=0

def main():
    Data = [1,2,3,4,5,6,7]
    print("INput Data :",Data)
    FData = list(filter(CheckOddNo,Data))

    print("Odd No :",FData)

if __name__=="__main__":
    main()
