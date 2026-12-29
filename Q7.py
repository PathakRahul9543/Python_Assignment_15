# Write a lambda function using filter() which accepts a list of strings  and returns a list of strings having length grrater than 5 

from functools import reduce 

CheckLength = lambda str :(len(str)> 5)

def main():
    Data  = ["Python","Csharpe","Java","HTML","DJango"]

    print("Input Data :",Data)

    FData = list(filter(CheckLength,Data))

    print("Strings Having Length Greater Than 5 :",FData)

if __name__=="__main__":
    main()    

