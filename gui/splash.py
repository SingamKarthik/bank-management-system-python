import ttkbootstrap as tb
from gui.login import LoginPage
from PIL import Image, ImageTk

class SplashScreen:

    def __init__(self, root):

        frame = tb.Frame(root, bootstyle="dark")
        frame.pack(fill="both", expand=True)

        # ===== LOGO =====
        img = Image.open("assets/logo.jpg")
        img = img.resize((180,180))
        self.logo = ImageTk.PhotoImage(img)

        tb.Label(frame, image=self.logo).pack(pady=20)

        # ===== BANK NAME =====
        tb.Label(frame,
                 text="BROTHERS TRUSTABLE BANK",
                 font=("Montserrat", 38, "bold"),
                 bootstyle="inverse-dark").pack(pady=10)

        tb.Label(frame,
                 text="Secure • Fast • Reliable Banking System",
                 font=("Segoe UI", 16)).pack(pady=10)

        tb.Button(frame,
                  text="Enter Bank System",
                  bootstyle="success-outline",
                  width=25,
                  command=lambda:self.open_login(root)).pack(pady=40)

    def open_login(self, root):
        for w in root.winfo_children():
            w.destroy()
        LoginPage(root)
