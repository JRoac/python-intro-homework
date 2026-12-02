while True:

    try:
        numerator = int(input("Enter the numerator: "))
        break
    except ValueError:
        print("Please enter an integer. ")

while True:

    try:            
        denominator = int(input("Enter the denominator: "))
        answer = numerator / denominator
        print(answer)
        break
    
    except ZeroDivisionError:
        print("You can't divide by 0. Pick another denominator.")
    
    except ValueError:
        print("Please enter an integer for both the numerator and the denominator.")
        
   
        

    
