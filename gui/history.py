import ttkbootstrap as tb
from tkinter import simpledialog
from db import get_connection

class HistoryPage:

    def __init__(self,root):

        win=tb.Toplevel(root)
        win.title("Transaction History")
        win.geometry("650x400")

        columns=("ID","Type","Amount","Date")
        tree=tb.Treeview(win,columns=columns,show="headings")

        for col in columns:
            tree.heading(col,text=col)
            tree.column(col,anchor="center",width=150)

        tree.pack(fill="both",expand=True,pady=20)

        acc_no=simpledialog.askinteger("Account","Enter Account Number")
        if not acc_no:
            win.destroy(); return

        con=get_connection()
        cur=con.cursor()

        cur.execute("SELECT id,type,amount,date FROM transactions WHERE acc_no=%s",(acc_no,))
        for row in cur.fetchall():
            tree.insert("", "end", values=row)

        con.close()
