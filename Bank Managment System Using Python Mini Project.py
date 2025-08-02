# ATM - BANK MANAGMENT APP USING PY - BASIC BY UMANG GHOGHARI
# Instagram ; @Umang.66
# Instagram 2 : @thelatenightcoder

def atm():
    print("----- ATM BANK MANAGMENT -----")
    
    username = input("Your Username > ")
    pin = int(input("Your Pin > "))
    balance = int(input("Enter Your Total Balance > "))
    print("Your Balance is > ", balance)
    
    while(1):
        print("1 > Login \n2 > Exit")
        operations = int(input("----- SELECT OPERATIONS -----"))

        if operations == 1:
            username_validate = input("Enter User Name for Login > ")
            pin_validate = int(input("Enter PIN for Access > "))
            
            if username_validate == username and pin_validate == pin:
                print("You Are Successfully Logged In")

                
                while True:
                    print("\n2 > Withdraw Balance\n3 > Deposit\n4 > View Balance\n5 > Logout")
                    inner_op = int(input("----- SELECT ACTION -----"))

                    if inner_op == 2:
                        print(f"Your Current Balance Is {balance}")
                        Withdraw = int(input("Enter Amount You Want to Withdraw > "))
                        balance = balance - Withdraw
                        print(f"After Withdraw Your Balance is {balance}")

                    elif inner_op == 3:
                        print(f"Your Current Balance is {balance}")
                        deposit = int(input("Enter Amount You Want to Add in Your Account > "))
                        balance = balance + deposit
                        print(f"Now Your Account Balance Is {balance}")

                    elif inner_op == 4:
                        print(f"Your Balance is {balance}")

                    elif inner_op == 5:
                        print("You Are Logged Out")
                        break

                    else:
                        print("Invalid Option")
               

            else:
                print("Pin Or Username Is Wrong, Try Again")

        elif operations == 2:
            print("You Are Exited Now ")
            break

atm()
