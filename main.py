from tkinter import StringVar, messagebox
import customtkinter as ctk
from PIL import Image


ctk.set_appearance_mode("light")

root = ctk.CTk()

root.title("School Management System")

root.configure(fg_color="white")
root.state("zoomed")
root.resizable(False, False)

def login():
    if username.get() == "" or password.get() == "":
        messagebox.showerror("Error", "All fields are required")
    elif username.get() == "admin" and password.get() == "admin":
        messagebox.showinfo("Success", "Login successful")
        root.destroy()
        import new
    else:
        messagebox.showerror("Error", "Invalid username or password")


background_source = Image.open('new.jpg')
background_image = ctk.CTkImage(light_image=background_source,dark_image=background_source,size=(1400, 620),)
background_label = ctk.CTkLabel(root, image=background_image, text="")
background_label.place(x=0, y=0)

user_source = Image.open("test_user.png").convert("RGBA")
user_image = ctk.CTkImage(light_image=user_source,dark_image=user_source,size=(128, 128),)

user_img_label = ctk.CTkLabel(root, image=user_image, text="", fg_color="white")
user_img_label.place(relx=0.5, y=150, anchor="n")

username_icon_source = Image.open("_mdi_test.png")
username_icon = ctk.CTkImage(light_image=username_icon_source,dark_image=username_icon_source,size=(24, 24),)
password_icon_source = Image.open("lock.png")
password_icon = ctk.CTkImage(light_image=password_icon_source,dark_image=password_icon_source,size=(24, 24),)

users = ctk.CTkLabel(root,image=username_icon,text="Username",fg_color="white",text_color="black",font=("Arial", 15, "bold"),compound="left")
users.place(x=430, y=450)

passwords = ctk.CTkLabel(root,image=password_icon,text="Password",fg_color="white",text_color="black",font=("Arial", 15, "bold"),compound="left",)
passwords.place(x=430, y=500)

username = StringVar()
password = StringVar()

username_entry = ctk.CTkEntry(root,textvariable=username,width=230,font=("Times New Roman", 12, "bold"),text_color="black",fg_color="white",border_color="gray70",)
username_entry.place(x=560, y=450)

password_entry = ctk.CTkEntry(root,textvariable=password,width=230,font=("Times New Roman", 12, "bold"),text_color="black",fg_color="white",border_color="gray70",show="*",)
password_entry.place(x=560, y=500)

login_btn = ctk.CTkButton(root,text="Login",command=login,width=150,font=("Times New Roman", 12, "bold"),text_color="white",fg_color="blue",hover_color="#0b5ed7",)
login_btn.place(x=550, y=550)


root.mainloop()
