from tkinter import Tk
from gui import WhatsAppGUI

def main():
    root = Tk()
    root.after(200,lambda:root.iconbitmap("icon.ico"))
    root.after(0, lambda:root.state('zoomed'))
    app = WhatsAppGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()