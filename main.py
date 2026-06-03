import customtkinter as ctk
from tkinter import messagebox
from gui import WhatsAppGUI


def main():
    messagebox.showwarning(
            "Important Notice",
            "This program runs with different third party libraries and there is no use of official API anywhere.\nThe devloper is not responsible for any actions or future consequences happens to your account.\n"
            "By using this service, you are agreeing on our terms and conditions.",
        )
    root = ctk.CTk()

    # Icon — wrap in try so missing icon never crashes the app
    try:
        root.after(200, lambda: root.iconbitmap("icon.ico"))
    except Exception:
        pass

    root.after(0, lambda: root.state("zoomed"))

    app = WhatsAppGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()