correct_user = "admin"
correct_pass = "1234"

attempts = 3

while attempts > 0:
    try:
        u = input("Username: ")
        p = input("Password: ")

        if u == correct_user and p == correct_pass:
            print("Login successful")
            break
        else:
            raise Exception("Wrong credentials")

    except Exception as e:
        print(e)
        attempts -= 1
        print("Attempts left:", attempts)