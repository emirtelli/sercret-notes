import tkinter as tk
import base64
from tkinter import messagebox


# Encryption and decryption
def encrypt_text(message, key):
    encrypted = ""

    for i in range(len(message)):
        encrypted += chr(ord(message[i]) + ord(key[i % len(key)]))

    return encrypted


def decrypt_text(message, key):
    decrypted = ""

    for i in range(len(message)):
        decrypted += chr(ord(message[i]) - ord(key[i % len(key)]))

    return decrypted


# Base64 operations
def encode_text(data):
    return base64.b64encode(data.encode()).decode()


def decode_text(data):
    return base64.b64decode(data, validate=True).decode()


# Clear input fields
def clear_fields():
    title_entry.delete(0, tk.END)
    secret_textarea.delete("1.0", tk.END)
    masterkey_entry.delete(0, tk.END)


# Save and encrypt
def save_and_encrypt():
    title = title_entry.get().strip()
    note = secret_textarea.get("1.0", "end-1c")
    key = masterkey_entry.get()

    if not title or not note.strip() or not key.strip():
        messagebox.showerror("Error", "Please fill in all fields!")
        return

    try:
        encrypted_note = encode_text(encrypt_text(note, key))

        with open("notes.txt", "a", encoding="utf-8") as file:
            file.write(f"{title}\n")
            file.write("=======================\n")
            file.write(f"{encrypted_note}\n\n")

    except OSError:
        messagebox.showerror("Error", "Could not save the note!")
        return

    except ValueError:
        messagebox.showerror("Error", "Could not encrypt the note!")
        return

    messagebox.showinfo("Success", "Your note has been saved and encrypted!")
    clear_fields()


# Decrypt note
def decrypt_note():
    message = secret_textarea.get("1.0", "end-1c").strip()
    key = masterkey_entry.get()

    if not message or not key.strip():
        messagebox.showerror("Error", "Please enter your note and master key!")
        return

    try:
        decoded = decode_text(message)
        decrypted = decrypt_text(decoded, key)

    except ValueError:
        messagebox.showerror("Error", "Invalid encrypted note or master key!")
        return

    secret_textarea.delete("1.0", tk.END)
    secret_textarea.insert("1.0", decrypted)


# Window settings
window = tk.Tk()
window.title("Secret Notes")
window.config(padx=30, pady=30)

# Logo
logo = tk.PhotoImage(file="topsecret.png")
logo_label = tk.Label(window, image=logo)

# Widgets
title_label = tk.Label(
    window,
    text="Enter Your Title",
    font=("Arial", 9, "bold")
)

title_entry = tk.Entry(window, width=30)

secret_label = tk.Label(
    window,
    text="Enter Your Secret Note",
    font=("Arial", 9, "bold")
)

secret_textarea = tk.Text(
    window,
    width=40,
    height=15,
    font=("Arial", 9)
)

masterkey_label = tk.Label(
    window,
    text="Enter Your Master Key",
    font=("Arial", 9, "bold")
)

masterkey_entry = tk.Entry(window, width=30, show="*")

# Buttons
save_and_encrypt_button = tk.Button(
    window,
    text="Save and Encrypt",
    font=("Arial", 9, "bold"),
    command=save_and_encrypt
)

decrypt_button = tk.Button(
    window,
    text="Decrypt",
    font=("Arial", 9, "bold"),
    command=decrypt_note
)

# Layout
logo_label.pack(pady=40, padx=40)

title_label.pack(pady=5)
title_entry.pack(pady=5)

secret_label.pack(pady=5)
secret_textarea.pack(pady=3)

masterkey_label.pack(pady=5)
masterkey_entry.pack(pady=5)

save_and_encrypt_button.pack(pady=5)
decrypt_button.pack(pady=5)

window.mainloop()