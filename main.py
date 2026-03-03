from tkinter import *
from tkinter import messagebox
import random
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
    numbers = list("0123456789")
    symbols = list("!#$%&()*+")

    password_letters = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_numbers = [random.choice(numbers) for _ in range(random.randint(2, 4))]
    password_symbols = [random.choice(symbols) for _ in range(random.randint(2, 4))]

    password_list = password_letters + password_numbers + password_symbols
    random.shuffle(password_list)

    password = "".join(password_list)

    password_entry.delete(0, END)
    password_entry.insert(0, password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if website == "" or password == "":
        messagebox.showwarning(title="Oops", message="Please don't leave any fields empty!")
    else:
        is_ok = messagebox.askokcancel(
            title=website,
            message=f"These are the details entered:\nEmail: {email}\nPassword: {password}\nIs it ok to save?"
        )

        if is_ok:
            with open("data.txt", "a") as file:
                file.write(f"{website} | {email} | {password}\n")

            website_entry.delete(0, END)
            password_entry.delete(0, END)
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(height = 200, width = 200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100,100,image = logo_img)
canvas.grid(row=0, column=1)


website_label = Label(text="Website:")
website_label.grid(row = 1,column = 0,sticky = "e")
email_label = Label(text="Email/Username:")
email_label.grid(row = 2,column = 0,sticky = "e")
password_label = Label(text="Password:")
password_label.grid(row = 3,column = 0,sticky = "e")

website_entry = Entry(width=35)
website_entry.grid(row=1,column=1,columnspan=2,sticky = "w")
email_entry = Entry(width=35)
email_entry.grid(row=2,column=1,columnspan=2,sticky = "w")
password_entry = Entry(width=24)
password_entry.grid(row=3, column=1, sticky = "w")

generate_password_button = Button(text="Generate Password", command=generate_password)
generate_password_button.grid(row=3, column=2, sticky="w")
add_button = Button(text="Add", width=36, command=save)
add_button.grid(row = 4, column = 1, columnspan = 2, sticky = "w")

# def clear_fields():
#     website_entry.delete(0, END)
#     email_entry.delete(0, END)
#     password_entry.delete(0, END)

# clear_button = Button(text="Clear", command=clear_fields)
# clear_button.grid(row=4, column=1)
window.mainloop()