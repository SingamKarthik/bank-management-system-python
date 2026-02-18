import ttkbootstrap as tb
from gui.splash import SplashScreen

app = tb.Window(themename="cyborg")
app.title("National Trust Bank")
app.geometry("1000x650")

SplashScreen(app)

app.mainloop()
