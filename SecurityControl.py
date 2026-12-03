import random
import time

user = "Chase"
passw = "1234567"

username = input("Enter your username: ")
password = input("Enter your password: ")

expiry_time = 30 

attempts = 3

while attempts > 0:
    otp = int(random.randint(100000, 999999))

    if (username == user and password ==  passw):
        # If she doesnt mind it being printed on screen
        # print("Your One Time Password is: ", otp)
        
        with open("authenticator.text", "w") as file:
            file.write(str(otp))
        print("One Time Password sent to Authenticator File.")
        with open("authenticator.text", "r") as file:
            print("Code", file.read()) 

        start_time = time.time()
        enter_otp = int(input("Enter One Time Password within 30 seconds: "))
        end_time = time.time()

        if end_time - start_time > expiry_time:
            print("Your session has expired")
        
        elif (enter_otp == otp):
            print("Login Successful!")
            break

        else:
            attempts -= 1
            print("Login Unsuccessful")
            if attempts == 1:
                print("You have" ,attempts, "attempt remaining")
            else:
                print("You have" ,attempts, "attempts remaining")

    else:
        print("Failed to authenticate credentials.")
        break
else:
    print("Too many failed attempts. Account locked.")