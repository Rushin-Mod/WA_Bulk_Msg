from tkinter import Tk
from gui import WhatsAppGUI


def main():
    root = Tk()
    
    app = WhatsAppGUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()