correct_password="0209"
count = 1

while count <=3:
    p = input("Enter password:")
    
    if p == "0209":
        print("Login successful")
        break

    else:
        print("Wrong password")
        count += 1

if count>3:
    print("Account locked")