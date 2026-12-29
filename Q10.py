## Write a lambda function using Filter() which accepts a list of Numbers and returns the count of even numbers

EvenNo = lambda No: No%2==0

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    print("Input Data :",Data)
    
    FData = list(filter(EvenNo,Data))
    print("Count Of Even No :",len(FData))

if __name__=="__main__":
    main()
 