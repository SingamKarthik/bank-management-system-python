import ttkbootstrap as tb
from tkinter import messagebox
from models import Account

class CreateAccount:

    def __init__(self,root):

        win=tb.Toplevel(root)
        win.title("Create Account")
        win.geometry("400x450")

        self.acc=Account()

        tb.Label(win,text="Name").pack()
        self.name=tb.Entry(win); self.name.pack()

        tb.Label(win,text="Phone").pack()
        self.phone=tb.Entry(win); self.phone.pack()

        tb.Label(win,text="Initial Balance").pack()
        self.balance=tb.Entry(win); self.balance.pack()

        tb.Label(win,text="Account Type").pack()
        self.type=tb.Combobox(win,values=["Savings","Current"])
        self.type.pack()

        tb.Button(win,text="Create Account",bootstyle="success",
                  command=self.save).pack(pady=20)

    def save(self):

        acc_no,card,pin=self.acc.create(
            self.name.get(),
            self.phone.get(),
            float(self.balance.get()),
            self.type.get()
        )

        messagebox.showinfo("Account Created",
f"""Account Created Successfully!

Account Number: {acc_no}
ATM Card Number: {card}
ATM PIN: {pin}

Save this information!""")
