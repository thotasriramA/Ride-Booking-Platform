import uuid

users = []

def user_register():
    user_dict = {}

    # user name for registreastion
    name = input("enter your name: ")
    user_dict["name"] = name
    
    #----user phone number-------
    phone = input("enter a phone number: ")
    if len(phone) != 10 or not phone.isdigit():
        print("invalid phone number")
        phone = input("enter a valid number: ")
    else:
        user_dict["phone"] = int(phone)
    
    #-------mail addresss--------
    mail = input("enter a mail id: ")
    user_dict["mail"] = mail

    #---------password----------
    password = input("enter a password: ")
    alpha = any(passw.isalpha() for passw in password)
    digit = any(passw.isdigit() for passw in password)
    upper = any(passw.isupper() for passw in password)
    lenth = len(password) >= 6
    character = password in "!@#$%^&*()-+"
    if alpha and digit and upper and lenth and character:
        user_dict["password"] = password
        
    else:
        print("invalid password")
        return
                 
    #------gender--------
    gender = input("enter your gender: ")
    user_dict["gender"] = gender

    #-------user id generation------
    user_id = str(uuid.uuid4())
    user_dict["user_id"] = user_id
    users.append(user_dict)
    print("registrastion successfully!!")

#-------user login function---------
def user_login(users):
    
    mail_id = input("enter your mail id: ")
    verifying_data = None
    for detail in users:
        if detail["mail"] == mail_id:
            print("mail id verifye!!")
            verifying_data = detail
            break
    if verifying_data == None:
        print("maild not found!!")
        return

    attempts =3
    while attempts > 0:
        password = input("enter your password")
        if password == verifying_data["password"]:
            print("login sussessfully!!")
            verifying_data["pickup"] =  input("enter your pckup locastion: ")
            verifying_data["drop"] = input("enter your drop locastion: ")
            
            return
        else:
            attempts -= 1
            print(f'wrong password {attempts} are left')

    
 

#--------view detaios---------
def view_details():
    mail = input("enter mail id: ")
    password = input("enter password: ")
    for detail in users:
        if detail["mail"] == mail and detail["password"] == password:
            print("user details".upper())
            print(detail["mail"])
            print(detail["name"])
            print(detail["phone"])
            print(detail["gender"])
            return
        print("invalid mails id")




    






