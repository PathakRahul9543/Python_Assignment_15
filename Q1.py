#Write a lambda function using map() which accepts a list of numbers and returns a list of square of each number 


Square = lambda No : No * No

def main():
    Data = [1,2,3,4,5]
    print("Input Data :",Data)
    Mdata = list(map(Square,Data))
    print("Square of each Number :",Mdata)

if __name__=="__main__":
    main()