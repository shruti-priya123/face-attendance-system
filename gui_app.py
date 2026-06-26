import sys
import os
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import date
import csv

sys.path.insert(0, os.path.dirname(__file__))

from attendance_app.register import register_person
from attendance_app.recognize import run_recognition
import threading

ATTENDANCE_DIR = os.path.join(os.path.dirname(__file__), "attendance_app", "data", "attendance")

class FaceAttendanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Attendance System")
        self.root.geometry("700x500")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        self._build_header()
        self._build_buttons()
        self._build_table()
        self._load_attendance()

    def _build_header(self):
        tk.Label(self.root, text="Face Attendance System", font=("Helvetica", 20, "bold"),
                 bg="#1e1e2e", fg="#cdd6f4").pack(pady=15)

    def _build_buttons(self):
        frame = tk.Frame(self.root, bg="#1e1e2e")
        frame.pack(pady=5)

        tk.Button(frame, text="Register Person", font=("Helvetica", 12, "bold"),
                  bg="#89b4fa", fg="#1e1e2e", width=18, height=2,
                  command=self._register, relief="flat", cursor="hand2").grid(row=0, column=0, padx=10)

        tk.Button(frame, text="Mark Attendance", font=("Helvetica", 12, "bold"),
                  bg="#a6e3a1", fg="#1e1e2e", width=18, height=2,
                  command=self._mark_attendance_thread, relief="flat", cursor="hand2").grid(row=0, column=1, padx=10)

        tk.Button(frame, text="Refresh Table", font=("Helvetica", 12, "bold"),
                  bg="#f9e2af", fg="#1e1e2e", width=18, height=2,
                  command=self._load_attendance, relief="flat", cursor="hand2").grid(row=0, column=2, padx=10)

    def _build_table(self):
        frame = tk.Frame(self.root, bg="#1e1e2e")
        frame.pack(pady=15, fill="both", expand=True, padx=20)

        tk.Label(frame, text=f"Attendance - {date.today()}", font=("Helvetica", 12, "bold"),
                 bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w", pady=(0, 5))

        cols = ("Name", "Time")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings", height=12)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#313244", foreground="#cdd6f4",
                        fieldbackground="#313244", rowheight=28, font=("Helvetica", 11))
        style.configure("Treeview.Heading", background="#45475a", foreground="#cdd6f4",
                        font=("Helvetica", 11, "bold"))

        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=300)

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _load_attendance(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        csv_path = os.path.join(ATTENDANCE_DIR, f"{date.today()}.csv")
        if os.path.exists(csv_path):
            with open(csv_path, "r") as f:
                for row in csv.reader(f):
                    if row:
                        self.tree.insert("", "end", values=row)
        else:
            self.tree.insert("", "end", values=("No records yet", ""))

    def _register(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Register Person")
        dialog.geometry("400x200")
        dialog.configure(bg="#1e1e2e")
        dialog.grab_set()

        tk.Label(dialog, text="Name:", bg="#1e1e2e", fg="#cdd6f4",
                 font=("Helvetica", 11)).pack(pady=(20, 5))
        name_entry = tk.Entry(dialog, font=("Helvetica", 11), width=30)
        name_entry.pack()

        def start_register():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Error", "Please enter a name.", parent=dialog)
                return
            dialog.destroy()
            messagebox.showinfo("Info", "Webcam will open. Look at camera and press 'c' to capture.")
            try:
                register_person(name)
                messagebox.showinfo("Success", f"'{name}' registered successfully!")
            except Exception as e:
                messagebox.showerror("Error", str(e))

        tk.Button(dialog, text="Open Webcam & Register", font=("Helvetica", 11, "bold"),
                  bg="#89b4fa", fg="#1e1e2e", relief="flat", cursor="hand2",
                  command=start_register).pack(pady=20)

    def _mark_attendance_thread(self):
        messagebox.showinfo("Info", "Webcam will open. Press 'q' to stop and save attendance.")
        threading.Thread(target=self._mark_attendance, daemon=True).start()

    def _mark_attendance(self):
        try:
            result = run_recognition()
            self._load_attendance()
            messagebox.showinfo("Attendance", result or "Attendance process complete.")
        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = FaceAttendanceApp(root)
    root.mainloop()
