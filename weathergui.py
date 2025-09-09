import customtkinter as ctk
import requests
from dotenv import load_dotenv
import os
from fake_useragent import UserAgent
from datetime import date

load_dotenv()
api = os.getenv("key")
ctk.set_appearance_mode("dark")

window = ctk.CTk()
window.title()
window.geometry("800x400")

label = ctk.CTkLabel(window, text="Weather Of Today", font=("Arial", 16))
label.grid()

entry = ctk.CTkEntry(window, text_color="Cyan", font=("Arial", 21))
entry.grid(row=1, column=0)

label2 = ctk.CTkLabel(window, text="",font=("Arial", 24), text_color="Cyan")
label2.grid(row=2, column=3)

def search():
    try:
        value = entry.get()
        response = requests.get(f"http://api.weatherapi.com/v1/current.json?key={api}&q={value}")
        res = response.json()
        label2.configure(text=f"""Location: {res["location"]["name"]}
                            Condition: {res["current"]["condition"]["text"]}
                            Temperature: {res["current"]["temp_c"],"⁰C"}
                            As of Today: {date.today()}
                                """)
    except:
        label2.configure(text="Search for a Valid city")

button = ctk.CTkButton(window, text="Search", command=search)
button.grid(row=1, column=1)
window.mainloop()