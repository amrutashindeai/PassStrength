import tkinter as tk
from tkinter import messagebox


# ==========================================
# PASSWORD STRENGTH CHECKER
# Python + Tkinter
# ==========================================

def check_password():
    password = password_entry.get()

    if password == "":
        result_label.config(
            text="Please enter a password",
        )
        return

    # Password conditions
    length_ok = len(password) >= 8
    upper_ok = any(char.isupper() for char in password)
    lower_ok = any(char.islower() for char in password)
    number_ok = any(char.isdigit() for char in password)
    special_ok = any(not char.isalnum() for char in password)

    # Score
    score = sum([
        length_ok,
        upper_ok,
        lower_ok,
        number_ok,
        special_ok
    ])

    # Password strength
    if score <= 2:
        strength = "WEAK"
        result_color = "red"

    elif score <= 4:
        strength = "MEDIUM"
        result_color = "orange"

    else:
        strength = "STRONG"
        result_color = "green"

    # Display result
    result_label.config(
        text=f"Password Strength: {strength}",
        fg=result_color
    )

    # Update requirements
    update_requirement(length_label, length_ok)
    update_requirement(upper_label, upper_ok)
    update_requirement(lower_label, lower_ok)
    update_requirement(number_label, number_ok)
    update_requirement(special_label, special_ok)


def update_requirement(label, condition):
    if condition:
        label.config(
            text=label.original_text + "  ✓",
            fg="green"
        )
    else:
        label.config(
            text=label.original_text + "  ✗",
            fg="red"
        )


def clear_password():
    password_entry.delete(0, tk.END)

    result_label.config(
        text="Password Strength:",
        fg="white"
    )

    # Reset requirements
    for label in [
        length_label,
        upper_label,
        lower_label,
        number_label,
        special_label
    ]:
        label.config(
            text=label.original_text,
            fg="white"
        )


def show_hide_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("Password Strength Checker")
root.geometry("600x650")
root.resizable(False, False)

# Background
root.configure(bg="#121212")


# ==========================================
# TITLE
# ==========================================

title_label = tk.Label(
    root,
    text="🔐 Password Strength Checker",
    font=("Arial", 25, "bold"),
    bg="#121212",
    fg="#00BFFF"
)

title_label.pack(pady=(30, 10))


subtitle_label = tk.Label(
    root,
    text="Check how strong your password is",
    font=("Arial", 12),
    bg="#121212",
    fg="#AAAAAA"
)

subtitle_label.pack(pady=(0, 30))


# ==========================================
# PASSWORD LABEL
# ==========================================

password_label = tk.Label(
    root,
    text="Enter Password",
    font=("Arial", 14, "bold"),
    bg="#121212",
    fg="white"
)

password_label.pack(pady=(10, 8))


# ==========================================
# PASSWORD FRAME
# ==========================================

password_frame = tk.Frame(
    root,
    bg="#121212"
)

password_frame.pack()


password_entry = tk.Entry(
    password_frame,
    width=32,
    font=("Arial", 15),
    show="*",
    bg="#222222",
    fg="white",
    insertbackground="white",
    relief="flat"
)

password_entry.pack(
    side="left",
    ipady=10,
    padx=(0, 8)
)


# ==========================================
# SHOW / HIDE BUTTON
# ==========================================

show_button = tk.Button(
    password_frame,
    text="Show",
    command=show_hide_password,
    font=("Arial", 10, "bold"),
    bg="#333333",
    fg="white",
    activebackground="#444444",
    activeforeground="white",
    relief="flat",
    padx=10,
    pady=8
)

show_button.pack(side="left")


# ==========================================
# CHECK BUTTON
# ==========================================

check_button = tk.Button(
    root,
    text="CHECK PASSWORD",
    command=check_password,
    font=("Arial", 13, "bold"),
    bg="#00BFFF",
    fg="black",
    activebackground="#0099CC",
    relief="flat",
    padx=30,
    pady=12,
    cursor="hand2"
)

check_button.pack(pady=30)


# ==========================================
# RESULT
# ==========================================

result_label = tk.Label(
    root,
    text="Password Strength:",
    font=("Arial", 18, "bold"),
    bg="#121212",
    fg="white"
)

result_label.pack(pady=10)


# ==========================================
# REQUIREMENTS TITLE
# ==========================================

requirements_title = tk.Label(
    root,
    text="Password Requirements",
    font=("Arial", 15, "bold"),
    bg="#121212",
    fg="#00BFFF"
)

requirements_title.pack(pady=(20, 15))


# ==========================================
# REQUIREMENT LABELS
# ==========================================

def create_requirement(text):
    label = tk.Label(
        root,
        text=text,
        font=("Arial", 12),
        bg="#121212",
        fg="white",
        anchor="w"
    )

    label.pack(
        pady=4,
        padx=150,
        fill="x"
    )

    label.original_text = text

    return label


length_label = create_requirement(
    "Minimum 8 characters"
)

upper_label = create_requirement(
    "Capital letter (A-Z)"
)

lower_label = create_requirement(
    "Small letter (a-z)"
)

number_label = create_requirement(
    "Number (0-9)"
)

special_label = create_requirement(
    "Special character (@, #, $, !...)"
)


# ==========================================
# CLEAR BUTTON
# ==========================================

clear_button = tk.Button(
    root,
    text="CLEAR",
    command=clear_password,
    font=("Arial", 11, "bold"),
    bg="#333333",
    fg="white",
    activebackground="#444444",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=8,
    cursor="hand2"
)

clear_button.pack(pady=25)


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()