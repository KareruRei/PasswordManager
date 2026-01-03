import json
import os
#to get values of input from UI and transfer it into a JSON file
def getCreds(email_value, password_value, acc_select, status):
    email = email_value.get()
    password = password_value.get()
    acc = acc_select.get()
    
    if email and password and acc:
        new_data = {"account": acc, "email": email, "password": password}
        
        data = []
        if os.path.exists("credentials.json"):
            try:
                with open("credentials.json", "r") as f:
                    data = json.load(f)
            except json.JSONDecodeError:
                print("No JSON file detected. Creating...")
                
        data.append(new_data)
        with open("credentials.json", "w") as f:
            json.dump(data, f, indent=4)
            
        status.configure(text = "Password Saved")   
    else:
        status.configure(text = "Please fill up the required fields}")
