import uuid
import random

captain_data = []

def captain_register():
    captain_details = {}
    
    #-----basic details-----
    name = input("enter your name: ")
    captain_details["name"] = name

    phone = input("enter your phone number: ")
    if len(phone) != 10 or not phone.isdigit():
        print("enter a valid number!!")
        return
    else:
        
        captain_details["phone"] = phone
    
    gender = input("enter your gender: ")
    captain_details["gender"] = gender

    #----Kyc----
    driving_licence = input("enter driving licence number: ")
    captain_details["licence"] = driving_licence

    adhar_number =input("enter adhar number:vv ")
    if   len(adhar_number) !=12:
        print("enter valid adhar number: ")
        return
    else:
        captain_details["adhar_number"] = adhar_number

    age = input("enter your age: ")
    if int(age) >= 18:
        captain_details["age"] = int(age)
    else:
        print("age is must be above 18 ")
        return

    #----Bike deatails------
    vechical_type = input("enter vechical type: ")
    if vechical_type == "bike" or vechical_type == "car":
        captain_details["vechical_type"] = vechical_type
    else:
        print(f"this vechical {vechical_type} conn't accept for ride sorry")
        return

    bike_model = input("enter your bike model: ")
    captain_details["bike_model"] = bike_model
    
    captain_data["status"] = "offline"

    vechical_number = input(f"enter your {vechical_type} number: ")
    captain_details["vechical_number"] = vechical_number

    captain_details["id"] = uuid.uuid4()

    password = input("set your password: ")
    digit = any(i.isdigit() for i in password)
    alpha = any(i.isalpha() for i in password)
    upper = any(i.isupper() for i in password)
    character = any(i in "@#$%^&" for i in password)
    length = len(password) >= 6
    if digit and alpha and upper and character and length:
        captain_details["password"] = password
    else:
        print("enter a valid password")
        return

    captain_data.append(captain_details)

    print("register successfully!")

#----captain login--------

def captain_login(captain_data):
    phone = input("enter your phone number: ")

    verifying_data = None
    for verify in captain_data:
        if str(verify["phone"]) == phone:
            print("phone number verified!!")
            verifying_data = verify
            break
    if verifying_data == None:
        print("number not registerd!!")
        return
    

    attempts = 3
    while attempts >0:
        password = input("enter your password")
        if password == verifying_data["password"]:
            print("login sucessfull!!")
            verifying_data["status"] = "online"
            verifying_data["locastion"] = input("enter your current locastion: ")
        

            
            return
        else:
            attempts -= 1
            print(f"enter correct password {attempts} left: ")
            if attempts == 0:
                print("maximum limits reach plzz forget your password!")
                return
    
    

    otp = random.randint(1111,9999)
    print("yout otp is ",otp)
    enter_otp = input("enter otp: ")
    if str(otp) == enter_otp:
        new_password = input("set your password: ")
        digit = any(i.isdigit() for i in new_password)
        alpha = any(i.isalpha() for i in new_password)
        character = any(i in "!@#$%^&" for i in new_password)   
        upper = any(i.isupper() for i in new_password)
        length = len(new_password) >= 6

        if digit and alpha and character and length and upper: 
            verifying_data["password"] = new_password
            print("password set sucessfully!!")
        
    
        else:
            print("set a valid password!!")


        
        
    
        


                        


     





    
    
