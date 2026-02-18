import ttkbootstrap as tb
from tkinter import messagebox
from models import Account

class TransactionUI:

    def __init__(self,root):

        win=tb.Toplevel(root)
        win.title("Transactions")
        win.geometry("400x400")

        self.acc=Account()

        tb.Label(win,text="Account Number").pack()
        self.accno=tb.Entry(win); self.accno.pack()

        tb.Label(win,text="Amount").pack()
        self.amount=tb.Entry(win); self.amount.pack()

        tb.Label(win,text="PIN (for withdraw)").pack()
        self.pin=tb.Entry(win,show="*"); self.pin.pack()

        tb.Button(win,text="Deposit",bootstyle="success",
                  command=self.deposit).pack(pady=10)

        tb.Button(win,text="Withdraw",bootstyle="danger",
                  command=self.withdraw).pack(pady=10)

    def deposit(self):
        self.acc.deposit(self.accno.get(),float(self.amount.get()))
        messagebox.showinfo("Done","Money Deposited")

    def withdraw(self):
        msg=self.acc.withdraw(self.accno.get(),float(self.amount.get()),self.pin.get())
        if msg=="Success":
            messagebox.showinfo("Done","Money Withdrawn")
        else:
            messagebox.showerror("Error",msg)
