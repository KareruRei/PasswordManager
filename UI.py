from customtkinter import * 
from tkinter import IntVar, Toplevel
from PIL import Image
from Logic import getCreds
#main add app
def add_app():
    app = CTk()
    app.geometry("400x400")
    app.title("Save Passwords")
    app.configure(fg_color = "#48426D")
    return app
#main add ui
def add_ui(app):
    
    pass_man = CTkLabel(app, text = "Add Password", font = CTkFont(family="Century Gothic", size= 25), text_color="#F0C38E", justify = "left")
    pass_man.pack(anchor = "center", side = "top",padx = (0,0), pady = (41, 0))
    
    entry_frame = CTkFrame(app, fg_color="#312C51")
    entry_frame.pack(anchor = "center", side = "top",padx = (0,0), pady = (20, 0))
          
    account = CTkLabel(entry_frame,
                     text = "Select your account",
                     font = CTkFont(family="Century Gothic"), 
                     text_color ="#F0C38E",
                     justify = "left")
    account.pack(anchor="center", side = "top", padx = (0,0), pady = (10, 0))
    
    accounts = ["Facebook", "Twitter", "Google", "LinkedIn", "Instagram", 
                "Snapchat", "Reddit", "GitHub", "Discord", "Twitch", "YouTube"]
    
    acc_select = CTkComboBox(entry_frame, 
                             values = accounts, 
                             width = 100,
                             fg_color = "#C7B7A3",
                             dropdown_fg_color = "#C7B7A3",
                             font = CTkFont(family="Century Gothic"),
                             text_color = "#312C51",
                             dropdown_text_color = "#312C51",
                             dropdown_hover_color="#312C51",
                             border_color="",
                             button_color="#48426D")
    acc_select.pack(anchor = "center", side = "top", padx = 10, pady = (0,0))
    
    email = CTkLabel(entry_frame,
                    text = "Email",
                     font = CTkFont(family="Century Gothic"), 
                     text_color ="#F0C38E",
                     justify = "left")
    email.pack(anchor="center", side = "top", padx = (0,0), pady = (10, 0))
    email_value = CTkEntry(entry_frame, 
                           placeholder_text = "Email", 
                           font=CTkFont(family = "Century Gothic"), 
                           fg_color = "#C7B7A3", 
                           border_color = "",
                           placeholder_text_color="#675E9C", 
                           text_color = "#312C51")
    email_value.pack(anchor = "center", 
                     expand = True, 
                     padx = 10, 
                     pady = (0,10))
    
    password = CTkLabel(entry_frame,
                     text = "Password",
                     font = CTkFont(family="Century Gothic"), 
                     text_color ="#F0C38E",
                     justify = "left")
    password.pack(anchor="center", side = "top", padx = (0,0), pady = (0, 0))
    password_value = CTkEntry(entry_frame, 
                              placeholder_text = "Password", 
                              font=CTkFont(family = "Century Gothic"), 
                              show = "*", 
                              fg_color = "#C7B7A3", 
                              border_color = "",
                              placeholder_text_color="#675E9C",
                              text_color = "#312C51")
    password_value.pack(anchor = "center", 
                        expand = True, 
                        padx = 10, 
                        pady = (0,10))
    
    btn = CTkButton(entry_frame,
                    text = "Save", 
                    text_color= "#312C51",
                    font = CTkFont(family="Century Gothic"),
                    fg_color = "#F0C38E", 
                    hover_color="#312C51",
                    width= 10,
                    command = lambda :getCreds(email_value, password_value, acc_select,status))
    btn.pack(anchor = "center", 
             expand = True, 
             padx = 30, 
             pady = (0,10))
    
    status = CTkLabel(app,
                     text = "Waiting Input",
                     font = CTkFont(family="Century Gothic"), 
                     text_color ="#F0C38E",
                     justify = "left")
    status.pack(anchor = "center", 
                        expand = True, 
                        padx = 10, 
                        pady = (0,10))
    
