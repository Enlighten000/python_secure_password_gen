import secrets
import string
import tkinter as tk
from tkinter import messagebox

def generate():
    # Length of 20 provides high entropy (super secure)
    length = 20
    # Includes Uppercase, Lowercase, Digits, and Special Characters
    alphabet = string.ascii_letters + string.digits + string.punctuation
    
    while True:
        password = ''.join(secrets.choice(alphabet) for i in range(length))
        # Validation: Ensure it contains at least one of every type
        if (any(c.islower() for c in password) and 
            any(c.isupper() for c in password) and 
            any(c.isdigit() for c in password) and 
            any(c in string.punctuation for c in password)):
            
            entry.delete(0, tk.END)
            entry.insert(0, password)
            break

def copy_to_clipboard():
    password = entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        # Required for some Linux/Windows environments to "finalize" the copy
        root.update() 
        messagebox.showinfo("Success", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Empty", "Generate a password first!")

# Initialize the Window
root = tk.Tk()
root.title("Secure Pass Gen")
root.geometry("350x180")
root.resizable(False, False)

# UI Elements
tk.Label(root, text="Secure Password Generator", font=("Arial", 12, "bold")).pack(pady=10)

entry = tk.Entry(root, width=30, justify='center', font=("Courier", 10))
entry.pack(pady=5)

# Button Frame for layout
btn_frame = tk.Frame(root)
btn_frame.pack(pady=15)

tk.Button(btn_frame, text="Generate", width=10, command=generate).pack(side=tk.LEFT, padx=10)
tk.Button(btn_frame, text="Copy", width=10, command=copy_to_clipboard).pack(side=tk.LEFT, padx=10)

# Start the application
root.mainloop()