import customtkinter as ctk
from gui import WhatsAppGUI


def main():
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