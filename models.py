from db import get_connection
import random

class Account:

    def create(self,name,phone,balance,acc_type):
        con=get_connection()
        cur=con.cursor()

        card=str(random.randint(4000000000000000,4999999999999999))
        pin=random.randint(1000,9999)

        cur.execute("""INSERT INTO accounts(name,phone,balance,type,card_no,pin)
                       VALUES(%s,%s,%s,%s,%s,%s)""",
                    (name,phone,balance,acc_type,card,pin))

        con.commit()

        acc_no = cur.lastrowid

        con.close()
        return acc_no,card,pin

    def deposit(self,acc_no,amount):
        con=get_connection()
        cur=con.cursor()

        cur.execute("UPDATE accounts SET balance=balance+%s WHERE acc_no=%s",(amount,acc_no))
        cur.execute("INSERT INTO transactions(acc_no,type,amount) VALUES(%s,'DEPOSIT',%s)",(acc_no,amount))

        con.commit()
        con.close()

    def withdraw(self,acc_no,amount,pin):
        con=get_connection()
        cur=con.cursor()

        cur.execute("SELECT balance,pin FROM accounts WHERE acc_no=%s",(acc_no,))
        data=cur.fetchone()

        if not data: return "Account not found"

        bal,realpin=data
        if int(pin)!=realpin: return "Wrong PIN"
        if bal<amount: return "Insufficient Balance"

        cur.execute("UPDATE accounts SET balance=balance-%s WHERE acc_no=%s",(amount,acc_no))
        cur.execute("INSERT INTO transactions(acc_no,type,amount) VALUES(%s,'WITHDRAW',%s)",(acc_no,amount))

        con.commit()
        con.close()
        return "Success"
