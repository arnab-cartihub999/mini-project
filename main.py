import tkinter as tk
from tkinter import filedialog

# Caesar cipher encryption function
def caesar_encrypt(text, shift):
  result = ""
  for char in text:
    if char.isalpha():
      base = ord('A') if char.isupper() else ord('a')
      result += chr((ord(char) - base + shift) % 26 + base)
    else:
      result += char
  return result

# Main menu window
def show_main_menu():
  for widget in root.winfo_children():
    widget.destroy()
  root.title("Main Menu")
  root.geometry("370x300")
  root.configure(bg="#f0f4f8")

  title_label = tk.Label(root, text="Choose an Option", font=("Arial", 16, "bold"), bg="#f0f4f8", fg="#333")
  title_label.pack(pady=30)

  btn1 = tk.Button(root, text="Palindrome Checker", font=("Arial", 12), bg="#1976d2", fg="white", width=20,
           command=show_palindrome_checker)
  btn1.pack(pady=10)

  btn2 = tk.Button(root, text="Word Frequency Checker", font=("Arial", 12), bg="#388e3c", fg="white", width=20,
           command=show_word_frequency_checker)
  btn2.pack(pady=10)

# Palindrome checker window
def show_palindrome_checker():
  for widget in root.winfo_children():
    widget.destroy()
  root.title("Palindrome Checker")
  root.geometry("370x300")
  root.configure(bg="#f0f4f8")

  title_label = tk.Label(root, text="Palindrome Checker", font=("Arial", 16, "bold"), bg="#f0f4f8", fg="#333")
  title_label.pack(pady=15)

  frame = tk.Frame(root, bg="#f0f4f8")
  frame.pack(pady=10)

  word_label = tk.Label(frame, text="Enter word:", font=("Arial", 12), bg="#f0f4f8")
  word_label.grid(row=0, column=0, padx=5, pady=5)

  entry_var = tk.StringVar()
  word_entry = tk.Entry(frame, textvariable=entry_var, font=("Arial", 12), width=20)
  word_entry.grid(row=0, column=1, padx=5, pady=5)

  shift_frame = tk.Frame(root, bg="#f0f4f8")
  shift_frame.place(x=290, y=10)

  shift_label = tk.Label(shift_frame, text="Shift:", font=("Arial", 9), bg="#f0f4f8")
  shift_label.pack(side=tk.LEFT)

  shift_var = tk.StringVar(value="0")
  shift_entry = tk.Entry(shift_frame, textvariable=shift_var, font=("Arial", 9), width=3)
  shift_entry.pack(side=tk.LEFT)

  result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="#f0f4f8", fg="#00796b")
  result_label.pack(pady=10)

  def palindrome_check():
    word = entry_var.get().strip()
    try:
      shift = int(shift_var.get())
    except ValueError:
      result_label.config(text="Invalid shift value.", fg="#d32f2f")
      return
    if not word:
      result_label.config(text="Please enter a word.", fg="#d32f2f")
      return
    encrypted = caesar_encrypt(word, shift)
    if encrypted == encrypted[::-1]:
      result_label.config(text=f"Encrypted: {encrypted}\nPalindrome", fg="#388e3c")
      back_btn = tk.Button(root, text="Back", command=show_main_menu, font=("Arial", 10), bg="#bdbdbd", fg="black", width=8)
      back_btn.pack(pady=5)
    else:
      result_label.config(text=f"Encrypted: {encrypted}\nNot a palindrome", fg="#d32f2f")
      back_btn = tk.Button(root, text="Back", command=show_main_menu, font=("Arial", 10), bg="#bdbdbd", fg="black", width=8)
      back_btn.pack(pady=5)

  check_btn = tk.Button(root, text="Check", command=palindrome_check, font=("Arial", 12), bg="#1976d2", fg="white", width=12)
  check_btn.pack(pady=10)


# Word frequency checker window
def show_word_frequency_checker():
  for widget in root.winfo_children():
    widget.destroy()
  root.title("Word Frequency Checker")
  root.geometry("400x320")
  root.configure(bg="#f0f4f8")

  title_label = tk.Label(root, text="Word Frequency Checker", font=("Arial", 16, "bold"), bg="#f0f4f8", fg="#333")
  title_label.pack(pady=15)

  file_frame = tk.Frame(root, bg="#f0f4f8")
  file_frame.pack(pady=10)

  file_label = tk.Label(file_frame, text="File name:", font=("Arial", 12), bg="#f0f4f8")
  file_label.grid(row=0, column=0, padx=5, pady=5)

  file_var = tk.StringVar()
  file_entry = tk.Entry(file_frame, textvariable=file_var, font=("Arial", 12), width=20)
  file_entry.grid(row=0, column=1, padx=5, pady=5)

  def browse_file():
    filename = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
    if filename:
      file_var.set(filename)

  browse_btn = tk.Button(file_frame, text="Browse", command=browse_file, font=("Arial", 10), bg="#1976d2", fg="white", width=8)
  browse_btn.grid(row=0, column=2, padx=5, pady=5)

  word_frame = tk.Frame(root, bg="#f0f4f8")
  word_frame.pack(pady=10)

  word_label = tk.Label(word_frame, text="Word to check:", font=("Arial", 12), bg="#f0f4f8")
  word_label.grid(row=0, column=0, padx=5, pady=5)

  word_var = tk.StringVar()
  word_entry = tk.Entry(word_frame, textvariable=word_var, font=("Arial", 12), width=20)
  word_entry.grid(row=0, column=1, padx=5, pady=5)

  shift_frame = tk.Frame(root, bg="#f0f4f8")
  shift_frame.place(x=320, y=10)

  shift_label = tk.Label(shift_frame, text="Shift:", font=("Arial", 9), bg="#f0f4f8")
  shift_label.pack(side=tk.LEFT)

  shift_var = tk.StringVar(value="0")
  shift_entry = tk.Entry(shift_frame, textvariable=shift_var, font=("Arial", 9), width=3)
  shift_entry.pack(side=tk.LEFT)

  result_label = tk.Label(root, text="", font=("Arial", 11), bg="#f0f4f8", fg="#00796b", justify=tk.LEFT)
  result_label.pack(pady=10)

  def word_frequency_check():
    filename = file_var.get().strip()
    word_to_check = word_var.get().strip()
    try:
      shift = int(shift_var.get())
    except ValueError:
      result_label.config(text="Invalid shift value.", fg="#d32f2f")
      return
    if not filename:
      result_label.config(text="Please enter a file name.", fg="#d32f2f")
      return
    if not word_to_check:
      result_label.config(text="Please enter a word to check.", fg="#d32f2f")
      return
    try:
      with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    except Exception as e:
      result_label.config(text=f"Error reading file:\n{e}", fg="#d32f2f")
      return
    encrypted_text = caesar_encrypt(text, shift)
    words = [w for w in encrypted_text.split() if w.isalpha()]
    encrypted_word_to_check = caesar_encrypt(word_to_check, shift)
    count = words.count(encrypted_word_to_check)
    result_label.config(
      text=f"Encrypted word: {encrypted_word_to_check}\nFrequency: {count}",
      fg="#388e3c"
    )

  check_btn = tk.Button(root, text="Check", command=word_frequency_check, font=("Arial", 12), bg="#388e3c", fg="white", width=12)
  check_btn.pack(pady=10)

  back_btn = tk.Button(root, text="Back", command=show_main_menu, font=("Arial", 10), bg="#bdbdbd", fg="black", width=8)
  back_btn.pack(pady=5)

# Create main window
root = tk.Tk()
show_main_menu()
root.mainloop()