correct_password = "admin"

presswords = ["123456","admin","password","qwerty"]

for p in presswords:
    print("Trying password:",p)

    if p == correct_password:
        print("Login success!")
        break