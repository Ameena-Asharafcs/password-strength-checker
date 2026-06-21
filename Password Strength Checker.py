def check_length(password):
    length = False
    point1 = 0
    if len(password) >= 8:
        point1 = 1
        length = True
    return point1,length

def check_uppercase(password):
    uppercase = False
    point2 = 0
    for ch in password:
        if ch.isupper():
            uppercase = True
            break
    if uppercase:
        point2 = 1
    return point2,uppercase

def check_lowercase(password):
    lowercase = False
    point3= 0

    for ch in password:
        if ch.islower():
            lowercase = True
            break
    if lowercase:
        point3 = 1
    return point3,lowercase

def check_number(password):
    anynumber = False
    point4 = 0
    for ch in password:
        if ch.isdigit():
            anynumber = True
            point4 = 1
            break
    return point4,anynumber

def check_special_character(password):
    special = ["!","@","#","$","%","^","&","*"]
    specialCharacter = False
    point5 = 0

    for ch in password:
        if ch in special:
            specialCharacter = True
            point5 = 1
            break
    
    return point5,specialCharacter


def calculate_strength(point1,point2,point3,point4,point5):
    Total_points = point1 + point2 + point3 + point4 +point5

    if Total_points <= 2 :
        Strength = "Weak"
    elif Total_points <= 4:
        Strength = "Medium"
    else:
        Strength = "Strong"
    return Strength

def suggestion(length,uppercase,lowercase,anynumber,specialCharacter):
    print("Suggestions:")
    if not length:
        print("Increase length to at least 8 characters")

    if not uppercase:
        print("Add uppercase letter")

    if not lowercase:
        print("Add lowercase letter")

    if not anynumber:
        print("Add a number")

    if not specialCharacter:
        print("Add special character")

def options():
    while True:
        option = int(input(f"1. Check Password\n2. Exit\nEnter Your choice:"))

        if option == 1:
            password = input("Enter the password:")
            point1, length = check_length(password)
            point2, uppercase = check_uppercase(password)
            point3, lowercase = check_lowercase(password)
            point4, anynumber = check_number(password)
            point5, specialCharacter = check_special_character(password)

            strength = calculate_strength(point1,point2,point3,point4,point5)
            print(f"Password Strength: {strength}")
            suggestion(length, uppercase, lowercase, anynumber, specialCharacter)
        elif option == 2:
            exit()
        else:
            while True:
                print("Invalid Input, TRY AGAIN")
                option = int(input(f"1. Check Password\n2. Exit\nEnter Your choice:"))
            

options()
        
