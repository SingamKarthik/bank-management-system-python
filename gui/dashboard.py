import ttkbootstrap as tb
from gui.create_account import CreateAccount
from gui.transactions import TransactionUI
from gui.history import HistoryPage

class Dashboard:

    def __init__(self, root):

        frame = tb.Frame(root, padding=40)
        frame.pack(fill="both", expand=True)

        tb.Label(frame,text="BANK CONTROL PANEL",
                 font=("Montserrat",26,"bold")).pack(pady=30)

        tb.Button(frame,text="Create Account",width=25,bootstyle="success",
                  command=lambda:CreateAccount(root)).pack(pady=10)

        tb.Button(frame,text="Deposit / Withdraw",width=25,bootstyle="info",
                  command=lambda:TransactionUI(root)).pack(pady=10)

        tb.Button(frame,text="Transaction History",width=25,bootstyle="warning",
                  command=lambda:HistoryPage(root)).pack(pady=10)

        tb.Button(frame,text="Exit",width=25,bootstyle="danger",
                  command=root.destroy).pack(pady=20)
