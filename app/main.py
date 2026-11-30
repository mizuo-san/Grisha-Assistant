import tkinter
import customtkinter
import requests

API_URL_START = 'http://127.0.0.1:5002/start/'
API_URL_STOP = 'http://127.0.0.1:5002/stop/'
STATUS = False

but_tk = tkinter.Tk()
but_tk.geometry("400x500")
but_tk.title("Grigorius")
but_tk["bg"] = "gray22"

customtkinter.set_appearance_mode("System")


def button_function():
    global STATUS
    if STATUS:
        button.configure(text='🎤')
        STATUS = False
        try:
            requests.get(API_URL_STOP, timeout=2)
        except requests.RequestException:
            pass
    else:
        button.configure(text='🔊')
        STATUS = True
        try:
            requests.get(API_URL_START, timeout=2)
        except requests.RequestException:
            pass


button = customtkinter.CTkButton(
    master=but_tk,
    width=300,
    height=400,
    corner_radius=15,
    command=button_function,
    fg_color="Light Grey",
    text_color="Black",
    text="🎤"
)
button.place(relx=0.5, rely=0.5, anchor=tkinter.CENTER)

but_tk.mainloop()
