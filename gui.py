import customtkinter as ctk
import tkinter
from tkinter import filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

import os
import threading
import random
import time

from whatsapp_sender import WhatsAppSender

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class WhatsAppGUI:

    def __init__(self, root):

        self.root = root

        self.root.title("WhatsApp Bulk Sender")
        self.root.geometry("1100x650")
        self.root.minsize(950, 600)

        # Sender object
        self.sender = WhatsAppSender()

        # Files
        self.numbers_file = ""
        self.message_file = ""
        self.attachment_file = None

        # State
        self.is_running = False

        self.create_ui()
            
    def create_ui(self):
        self.main_frame = ctk.CTkFrame(self.root)
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )
        self.left_panel = ctk.CTkFrame(
            self.main_frame,
            width=320
        )
        self.left_panel.pack(
            side="left",
            fill="y",
            padx=(0, 10)
        )
        self.left_panel.pack_propagate(False)
        self.right_panel = ctk.CTkFrame(
            self.main_frame
        )

        self.right_panel.pack(
            side="right",
            fill="both",
            expand=True
        )
        title = ctk.CTkLabel(
            self.left_panel,
            text="WhatsApp Bulk Sender",
            font=("Helvetica Neue", 26, "bold")
        )

        title.pack(pady=(25, 20))
        self.numbers_btn = ctk.CTkButton(
            self.left_panel,
            text="Select Numbers File",
            command=self.select_numbers_file,
            height=45
        )
        self.numbers_btn.pack(
            fill="x",
            padx=20,
            pady=10
        )
        self.message_btn = ctk.CTkButton(
            self.left_panel,
            text="Select Message File",
            command=self.select_message_file,
            height=45
        )
        self.message_btn.pack(
            fill="x",
            padx=20,
            pady=10
        )
        self.attachment_btn = ctk.CTkButton(
            self.left_panel,
            text="Select Attachment",
            command=self.select_attachment,
            height=45
        )
        self.attachment_btn.pack(
            fill="x",
            padx=20,
            pady=10
        )
        self.numbers_label = ctk.CTkLabel(
            self.left_panel,
            text="No numbers file selected",
            wraplength=250,
            justify="left"
        )
        self.numbers_label.pack(
            padx=20,
            pady=(0, 10),
            anchor="w"
        )
        self.message_label = ctk.CTkLabel(
            self.left_panel,
            text="No message file selected",
            wraplength=250,
            justify="left"
        )
        self.message_label.pack(
            padx=20,
            pady=(0, 10),
            anchor="w"
        )
        self.attachment_label = ctk.CTkLabel(
            self.left_panel,
            text="No attachment selected",
            wraplength=250,
            justify="left"
        )
        self.attachment_label.pack(
            padx=20,
            pady=(0, 20),
            anchor="w"
        )
        self.progress = ctk.CTkProgressBar(
            self.left_panel
        )
        self.progress.pack(
            fill="x",
            padx=20,
            pady=(10, 5)
        )
        self.progress.set(0)
        self.progress_label = ctk.CTkLabel(
            self.left_panel,
            text="0%"
        )
        self.progress_label.pack()

        self.success_label = ctk.CTkLabel(
            self.left_panel,
            text="Success: 0",
            font=("Helvetica Neue", 14)
        )
        self.success_label.pack(pady=(20, 5))
        self.failed_label = ctk.CTkLabel(
            self.left_panel,
            text="Failed: 0",
            font=("Helvetica Neue", 14)
        )

        self.failed_label.pack(pady=(0, 20))

        self.start_btn = ctk.CTkButton(
            self.left_panel,
            text="START SENDING",
            fg_color="green",
            hover_color="#0A8F3D",
            height=50,
            command=self.start_thread
        )

        self.start_btn.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.stop_btn = ctk.CTkButton(
            self.left_panel,
            text="STOP",
            fg_color="red",
            hover_color="#AA0000",
            height=50,
            command=self.stop_sending
        )
        self.stop_btn.pack(
            fill="x",
            padx=20,
            pady=10
        )
        self.status_label = ctk.CTkLabel(
            self.left_panel,
            text="Status: Idle",
            font=("Helvetica Neue", 15, "bold")
        )

        self.status_label.pack(
            pady=25
        )

        self.designed_by_label = ctk.CTkLabel(
            self.left_panel,
            text="© Rushin Modi",
            font=("Helvetica Neue", 11),
            text_color="white"
        )

        self.designed_by_label.pack(
            pady=(0, 10)
        )

        self.version_label = ctk.CTkLabel(
            self.left_panel,
            text="v1.0.0",
            font=("Helvetica Neue", 10),
            text_color="gray"
        )

        self.version_label.pack(pady=(0, 10))

        logs_title = ctk.CTkLabel(
            self.right_panel,
            text="Live Logs",
            font=("Helvetica Neue", 22, "bold")
        )

        # self.log.config(state="disabled")

        logs_title.pack(
            pady=15
        )

        self.logs = ScrolledText(
            self.right_panel,
            bg="#1E1E1E",
            fg="white",
            insertbackground="white",
            font=("Consolas", 11),
            relief="flat",
            borderwidth=0,
            state="disabled"
        )

        self.logs.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

    def log(self, text):

        self.logs.configure(state="normal")
        self.logs.insert("end", text + "\n")
        self.logs.see("end")
        self.logs.configure(state="disabled")


    def select_numbers_file(self):

        messagebox.showinfo("Info","Make sure that your text file has all numbers in this format and in separate lines, \n (Code)XXXXXXXXXX")

        path = filedialog.askopenfilename(
            filetypes=[
                ("Supported Files", "*.txt *.csv *.xlsx"),
                ("All Files", "*.*")
            ]
        )

        if path:
            self.numbers_file = path

            filename=os.path.basename(path)

            self.numbers_label.configure(
                text=filename
            )

            self.log(f"Numbers file selected")

    def select_message_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if path:
            self.message_file = path

            filename = os.path.basename(path)

            self.message_label.configure(
                text=filename
            )

            self.log("Message file selected")

    def select_attachment(self):

        path = filedialog.askopenfilename()

        if path:
            self.attachment_file = path

            self.attachment_label.configure(
                text=path
            )

            self.log("Attachment selected")

    def start_thread(self):

        if self.is_running:
            return

        thread = threading.Thread(
            target=self.start_sending
        )

        thread.daemon = True
        thread.start()

    def start_sending(self):

        if not self.numbers_file:
            messagebox.showerror(
                "Error",
                "Select numbers file"
            )
            return

        if not self.message_file:
            messagebox.showerror(
                "Error",
                "Select message file"
            )
            return
        response=messagebox.askyesno("Check","Make sure that all of the system written files are clear for new enties.")
        if response:
            pass
        else:
            return
        self.is_running = True

        self.start_btn.configure(
            state="disabled"
        )

        self.status_label.configure(
            text="Status: Running"
        )
        self.progress.set(0)
        self.sender.start_driver()
        self.log("Opening WhatsApp Web...")
        self.status_label.configure(
            text="Status: Waiting for QR Scan..."
        )
        self.log("Please scan QR code...")
        logged_in = self.sender.wait_for_login()
        if not logged_in:
            self.log("Login failed")
            self.status_label.configure(
                text="Status: Login Failed"
            )
            self.start_btn.configure(
                state="normal"
            )
            self.is_running = False
            return
        self.status_label.configure(
            text="Status: Logged In"
        )

        self.log("WhatsApp login successful")
        with open(self.numbers_file, 'r') as f:

            numbers = [
                "".join(filter(str.isdigit, n))
                for n in f.readlines()
            ]

        with open(self.message_file, 'r', encoding='utf-8') as f:
            message = f.read()

        success_count = 0
        failed_count = 0

        total = len(numbers)

        self.log(f"Loaded {total} contacts")

        # Sending loop
        for index, number in enumerate(numbers, start=1):

            if not self.sender.running:

                self.log("Stopped by user")
                break

            if not number:
                continue

            self.log(f"[{index}/{total}] Sending to {number}")

            success, result = self.sender.send_message(
                number,
                message,
                self.attachment_file
            )

            if success:
                success_count += 1
                self.log(f"SUCCESS: {number}")
                with open("sent.txt", "a") as f:
                    f.write(number + "\n")
            else:
                failed_count += 1
                self.log(f"FAILED: {number}")
                self.log(result)
                with open("failed.txt", "a") as f:
                    f.write(number + "\n")
            
            self.success_label.configure(
                text=f"Success: {success_count}"
            )
            self.failed_label.configure(
                text=f"Failed: {failed_count}"
            )
            progress_value = index / total
            self.progress.set(progress_value)
            self.progress_label.configure(
                text=f"{round(progress_value * 100)}%"
            )
            # Human-like delay
            delay = random.uniform(5, 12)

            self.log(
                f"Waiting {round(delay, 2)} seconds..."
            )

            time.sleep(delay)

            if index % 20 == 0:

                cooldown = random.uniform(60, 180)

                self.log(
                    f"Cooling down for "
                    f"{round(cooldown, 2)} seconds..."
                )

                time.sleep(cooldown)

        self.sender.close()

        self.status_label.configure(
            text="Status: Completed"
        )

        self.start_btn.configure(
            state="normal"
        )

        self.is_running = False

        self.log("TASK COMPLETED")

    def stop_sending(self):

        self.sender.stop()

        self.status_label.configure(
            text="Status: Stopping..."
        )

        self.log("Stopping...")

if __name__ == "__main__":

    root = ctk.CTk()
    root.after(0, lambda:root.state('zoomed'))
    icon = tkinter.PhotoImage(file="icon.png")
    root.iconphoto(True, icon)
    app = WhatsAppGUI(root)
    root.mainloop()