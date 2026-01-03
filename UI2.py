import json
from customtkinter import *
import os
#main manager app
def manager_app():
    app = CTk()
    app.geometry("400x200")
    app.title("Viewer")
    app.configure(fg_color = "#48426D")
    return app
#main manager ui
def manager_ui(app):
    if not os.path.exists("credentials.json"):
        message = CTkLabel(app, 
                           text="No credentials found",
                           text_color="#F0C38E",
                           font = CTkFont(family="Century Gothic"))
        message.pack(pady=10)
        return

    with open("credentials.json", "r") as f:
        credentials = json.load(f)

    manager_frame = CTkScrollableFrame(app, 
                                       width=400, 
                                       height=300, 
                                       fg_color="#312C51", 
                                       scrollbar_button_color="#48426D",
                                       scrollbar_button_hover_color="#F0C38E")
    manager_frame.pack(padx=20, pady=20, fill="both", expand=True)

    for i, entry in enumerate(credentials):
        account = CTkLabel(manager_frame, 
                                 text=f"Account: {entry['account']}", 
                                 font=("Century Gothic", 14),
                                 text_color="#F0C38E")
        account.pack(anchor="w", padx=10, pady=(15, 2))
        
        email = CTkLabel(manager_frame, 
                         text=f"Email: {entry['email']}", 
                         font=("Century Gothic", 12),
                         text_color="#F0C38E")
        email.pack(anchor="w", padx=10, pady=(0, 2))
        
        password_label = CTkLabel(manager_frame, 
                                  text=f"Password: {entry['password']}", 
                                  font=("Century Gothic", 12),
                                  text_color="#F0C38E")
        password_label.pack(anchor="w", padx=10, pady=(0, 10))