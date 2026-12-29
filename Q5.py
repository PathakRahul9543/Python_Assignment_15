# Write a lambda function using reduce() which accepts a list of numbers and returns the maximumm elements

from functools import reduce 
Maximun = lambda A,B : A if A > B else B  

def main():
    Data = [1,2,3,4,5,6]
    print("Input Data :",Data)

    Rdata = reduce(Maximun,Data)
    print("Maximum No",Rdata)

if __name__=="__main__":
    main()
    