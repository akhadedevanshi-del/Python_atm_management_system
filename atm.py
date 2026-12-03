c=0
pin=1234
bal=5000

def deposit():
    global bal
    while True:
        try:
            dep=int(input("enter amount to deposit \n"))
            break
        except ValueError:
            print("enter numeric value only")
    bal=bal+dep
    print("remaining balance= ",bal)
def withdraw():
    global bal
    while True:
        try:
            withamt=int(input("enter withdrawal amount \n"))
            break
        except ValueError:
            print("enter numeric value only")
    
    if withamt<=bal:
        bal=bal-withamt
        print("withdraw successfull")
        print("remaining balance=",bal)
    else:
        print("insufficient balance")
def balance():
    print("your balance is =",bal)
def reset_pin():
    global pin
    new_pin=int(input("enter your new pin \n"))
    pin=new_pin

f=open("balance.txt","w")
f.write(f"your remaining balance is {bal}rs")
f.close()


while True:
    if c<3:
        while True:
            try:
                userpin=int(input("enter pin \n"))
                break
            except ValueError:
                print("enter numeric value only")
            
                
        if pin==userpin:
            
            print("1-deposit \n 2-withdraw \n 3-balance \n 4-reset pin \n 5- exit")
            
            choice=int(input("enter your choice \n"))
            if choice==1:
                deposit()
            elif choice==2:
                withdraw()
            elif choice==3:
                balance()
            elif choice==4:
                reset_pin()
            elif choice==5:
               break
            else:
                print("invalid choice")
            

        else:
            c+=1
            print("INVALID PIN")
    else:
        print("BLOCKED try after 5 min")
        break
        
        
    

    
    
