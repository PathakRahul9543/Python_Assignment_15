
## Write a lambda function using reduce() which accepts a list of numbers and returns the Minimum elements

from functools import reduce 

MinimunNo = lambda A,B :A if A<B else B

def main():
    Data = [1,2,3,4,5,6,7]
    print("Input Data :",Data)

    Rdata = reduce(MinimunNo,Data)

    print("Minimum NO :",Rdata)

if __name__ == "__main__":
    main() 