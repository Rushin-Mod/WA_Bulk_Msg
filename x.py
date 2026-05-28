# import tkinter as tk
# from tkinter import font

# root = tk.Tk()
# print(font.families()) 


import customtkinter as ctk

# Initialize CustomTkinter
app = ctk.CTk()

# Set the window title
app.title("Maximized CustomTkinter Window")

# Force the window to open in a maximized/zoomed state
app.state("zoomed")

# Run the application
app.mainloop()
