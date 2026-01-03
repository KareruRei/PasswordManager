from customtkinter import *
from UI import add_app, add_ui
from UI2 import manager_app, manager_ui

app = CTk()
app.geometry("800x500")
app.title("Password Vault")
app.configure(fg_color = "#1A1A1A")

def add_menu():
    app = add_app()
    add_ui(app)
    app.mainloop()
    
def manager():
    app = manager_app()
    manager_ui(app)
    app.mainloop()

# Create main container
main_frame = CTkFrame(app, fg_color="transparent")
main_frame.pack(expand=True, fill="both", padx=40, pady=40)

# Title and subtitle
title = CTkLabel(
    main_frame, 
    text="Password Vault",
    font=CTkFont(family="Inter", size=32, weight="bold"),
    text_color="#FFFFFF"
)
title.pack(pady=(0, 10))

subtitle = CTkLabel(
    main_frame,
    text="Securely store and manage your passwords",
    font=CTkFont(family="Inter", size=14),
    text_color="#888888"
)
subtitle.pack(pady=(0, 40))

# Button container
button_frame = CTkFrame(main_frame, fg_color="transparent")
button_frame.pack()

# Modern buttons with icons
add_btn = CTkButton(
    button_frame,
    text="Add Password",
    font=CTkFont(family="Inter", size=14),
    text_color="#FFFFFF",
    fg_color="#007AFF",
    hover_color="#0051A8",
    height=45,
    width=200,
    corner_radius=8,
    command=add_menu
)
add_btn.pack(pady=(0, 15))

view_btn = CTkButton(
    button_frame,
    text="View Passwords",
    font=CTkFont(family="Inter", size=14),
    text_color="#FFFFFF", 
    fg_color="#333333",
    hover_color="#444444",
    height=45,
    width=200,
    corner_radius=8,
    command=manager
)
view_btn.pack()

app.mainloop()