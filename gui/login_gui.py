import customtkinter as ctk
from tkinter import messagebox

from autentificare.autentificare import (
    inregistreaza_utilizator,
    autentifica_utilizator
)


class FereastraLogin:

    def __init__(self):
        self.fereastra = ctk.CTk()
        self.fereastra.title("Bloom | Welcome")
        self.fereastra.geometry("450x550")
        self.fereastra.configure(fg_color="#F8F1E5")

        ctk.CTkLabel(
            self.fereastra,
            text="bloom",
            font=("Georgia", 45, "bold"),
            text_color="#E94E91"
        ).pack(pady=(35, 10))

        ctk.CTkLabel(
            self.fereastra,
            text="Welcome to your little place journal",
            font=("Arial", 14),
            text_color="#54745D"
        ).pack(pady=10)

        self.username = ctk.CTkEntry(
            self.fereastra,
            placeholder_text="Username",
            width=280,
            height=45
        )
        self.username.pack(pady=15)

        self.parola = ctk.CTkEntry(
            self.fereastra,
            placeholder_text="Password",
            show="*",
            width=280,
            height=45
        )
        self.parola.pack(pady=15)

        ctk.CTkButton(
            self.fereastra,
            text="Login",
            width=280,
            height=45,
            fg_color="#E94E91",
            command=self.login
        ).pack(pady=15)

        ctk.CTkButton(
            self.fereastra,
            text="Create account",
            width=280,
            height=45,
            fg_color="#54745D",
            command=self.inregistrare
        ).pack(pady=10)

        self.fereastra.mainloop()

    def login(self):
        username = self.username.get()
        parola = self.parola.get()

        try:
            utilizator = autentifica_utilizator(username, parola)

            if utilizator is None:
                messagebox.showerror(
                    "Bloom",
                    "Username sau parola incorecta!"
                )
                return

            messagebox.showinfo(
                "Bloom",
                "Autentificare reusita!"
            )

            self.fereastra.destroy()

            from gui.fereastra_principala import FereastraPrincipala
            FereastraPrincipala(utilizator["username"])

        except ValueError as eroare:
            messagebox.showerror("Bloom", str(eroare))

    def inregistrare(self):
        username = self.username.get()
        parola = self.parola.get()

        try:
            inregistreaza_utilizator(username, parola)

            messagebox.showinfo(
                "Bloom",
                "Cont creat cu succes! Acum te poti autentifica."
            )

        except ValueError as eroare:
            messagebox.showerror("Bloom", str(eroare))

if __name__ == "__main__":
    FereastraLogin()