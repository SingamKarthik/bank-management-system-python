import ttkbootstrap as tb
from tkinter import messagebox
from db import get_connection
from gui.dashboard import Dashboard
from PIL import Image, ImageTk

class LoginPage:

    def __init__(self, root):

        self.root=root

        self.frame = tb.Frame(root, padding=40)
        self.frame.pack(expand=True)

        # ===== LOGO =====
        img = Image.open("assets/logo.jpg")
        img = img.resize((120,120))
        self.logo = ImageTk.PhotoImage(img)

        tb.Label(self.frame,image=self.logo).pack(pady=10)

        tb.Label(self.frame,text="BROTHERS TRUSTABLE BANK",
                 font=("Montserrat",22,"bold")).pack(pady=5)

        tb.Label(self.frame,text="ADMIN LOGIN",
                 font=("Segoe UI",14)).pack(pady=15)

        tb.Label(self.frame,text="Username").pack()
        self.user=tb.Entry(self.frame,width=30)
        self.user.pack(pady=10)

        tb.Label(self.frame,text="Password").pack()
        self.passw=tb.Entry(self.frame,show="*",width=30)
        self.passw.pack(pady=10)

        tb.Button(self.frame,text="Login",
                  bootstyle="success",
                  width=20,
                  command=self.login).pack(pady=25)

    def login(self):

        con=get_connection()
        cur=con.cursor()

        cur.execute("SELECT * FROM admin WHERE username=%s AND password=%s",
                    (self.user.get(),self.passw.get()))

        if cur.fetchone():
            messagebox.showinfo("Success","Login Successful")
            self.frame.destroy()
            Dashboard(self.root)
        else:
            messagebox.showerror("Error","Invalid Username or Password")

        con.close()
