import tkinter as tk
from tkinter import scrolledtext
from tkinter import font

# الگوریتم XOR آموزشی
def xor_encrypt(data: bytes, key: bytes = b"secret") -> bytes:
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

# --- Window Setup ---
root = tk.Tk()
root.title("MITM Chat Controller")
root.geometry("900x800")

# فونت بزرگتر
default_font = font.Font(size=16)

#  مهم‌ترین بخش برای ریسپانسیو شدن
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(2, weight=1)
root.grid_rowconfigure(0, weight=1)

# --- Frames ---
frame_A = tk.LabelFrame(root, text="Channel A → Middleman", padx=10, pady=10, font=default_font, bg="#25D366", fg="black")
frame_A.grid(row=0, column=0, sticky="nsew")

frame_middle = tk.LabelFrame(root, text="Middleman Controller", padx=10, pady=10, font=default_font, bg="#000000", fg="#00FF41")
frame_middle.grid(row=0, column=1, sticky="nsew")

frame_B = tk.LabelFrame(root, text="Channel B → Middleman", padx=10, pady=10, font=default_font, bg="#25D366", fg="black")
frame_B.grid(row=0, column=2, sticky="nsew")

# ستون‌ها داخل هر فریم هم ریسپانسیو می‌شوند
for frame in (frame_A, frame_middle, frame_B):
    frame.grid_columnconfigure(0, weight=1)
    frame.grid_rowconfigure(0, weight=1)

# --- Channel A Widgets ---
A_input = tk.Entry(frame_A, width=40, font=default_font)
A_input.pack(fill="x")

A_send_btn = tk.Button(frame_A, text="Send to B", width=25, font=default_font)
A_send_btn.pack(fill="x")

A_log = scrolledtext.ScrolledText(frame_A, width=40, height=25, font=default_font)
A_log.pack(fill="both", expand=True)

# --- Channel B Widgets ---
B_input = tk.Entry(frame_B, width=40, font=default_font)
B_input.pack(fill="x")

B_send_btn = tk.Button(frame_B, text="Send to A", width=25, font=default_font)
B_send_btn.pack(fill="x")

B_log = scrolledtext.ScrolledText(frame_B, width=40, height=25, font=default_font)
B_log.pack(fill="both", expand=True)

# --- Middleman Widgets ---
mid_inbox = scrolledtext.ScrolledText(frame_middle, width=45, height=20, font=default_font, bg="black", fg="#00FF41", insertbackground="#00FF41")
mid_inbox.pack(fill="both", expand=True)

tk.Label(frame_middle, text="Edited Message:", font=default_font, bg="black", fg="#00FF41").pack()

mid_edit = tk.Entry(frame_middle, width=45, font=default_font, bg="black", fg="#00FF41", insertbackground="#00FF41")
mid_edit.pack(fill="x")

mid_to_A = tk.Button(frame_middle, text="<--- Send to A", width=20, font=default_font, bg="#003300", fg="#00FF41", activebackground="#005500")
mid_to_A.pack(fill="x", pady=5)

mid_to_B = tk.Button(frame_middle, text="Send to B --->", width=20, font=default_font, bg="#003300", fg="#00FF41", activebackground="#005500")
mid_to_B.pack(fill="x", pady=5)

# ذخیره پیام آخر برای تشخیص فرستنده اصلی
last_sender = None
last_cipher = None

# --- Animation Function ---
def type_animation(widget, text, delay=20):
    widget.configure(state="normal")
    def insert_chars(index=0):
        if index < len(text):
            widget.insert(tk.END, text[index])
            widget.see(tk.END)
            widget.after(delay, insert_chars, index+1)
        else:
            widget.configure(state="normal")
    insert_chars()

# --- Event Handlers ---
def send_from_A():
    global last_sender, last_cipher
    msg = A_input.get().strip()
    if msg:
        cipher = xor_encrypt(msg.encode("utf-8"))
        last_sender = "A"
        last_cipher = cipher

        full_text = f"[A → Middleman]\nEncrypted: {cipher}\nDecrypted: {msg}\n\n"
        type_animation(mid_inbox, full_text)

        mid_edit.delete(0, tk.END)
        mid_edit.insert(0, msg)
        A_input.delete(0, tk.END)

def send_from_B():
    global last_sender, last_cipher
    msg = B_input.get().strip()
    if msg:
        cipher = xor_encrypt(msg.encode("utf-8"))
        last_sender = "B"
        last_cipher = cipher

        full_text = f"[B → Middleman]\nEncrypted: {cipher}\nDecrypted: {msg}\n\n"
        type_animation(mid_inbox, full_text)

        mid_edit.delete(0, tk.END)
        mid_edit.insert(0, msg)
        B_input.delete(0, tk.END)

def send_to_A():
    msg = mid_edit.get().strip()
    if msg:
        sender = "B" if last_sender == "B" else "Unknown"
        cipher = xor_encrypt(msg.encode("utf-8"))
        A_log.insert(tk.END, f"{sender} → A: {msg}\n(Encrypted sent: {cipher})\n\n")

def send_to_B():
    msg = mid_edit.get().strip()
    if msg:
        sender = "A" if last_sender == "A" else "Unknown"
        cipher = xor_encrypt(msg.encode("utf-8"))
        B_log.insert(tk.END, f"{sender} → B: {msg}\n(Encrypted sent: {cipher})\n\n")

# --- Assign Buttons ---
A_send_btn.config(command=send_from_A)
B_send_btn.config(command=send_from_B)
mid_to_A.config(command=send_to_A)
mid_to_B.config(command=send_to_B)

# --- Main Loop ---
root.mainloop()
