
import customtkinter as ctk
from tkinter import messagebox

from baza_date.review_db import adauga_review_db
from baza_date.database import creeaza_tabele
from baza_date.localuri_db import importa_localuri, obtine_toate_localurile
from baza_date.review_db import obtine_reviewuri_db, calculeaza_rating_db
from baza_date.favorite_db import adauga_favorit, obtine_favorite
from localuri.date_localuri import localuri
from cautare.cautare_fuzzy import cauta_fuzzy


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")


# PALETA BLOOM
CREM = "#F8F1E5"
ROZ = "#E94E91"
ROZ_DESCHIS = "#F4D6E3"
VERDE = "#54745D"
VERDE_DESCHIS = "#DCE7D8"
NEGRU = "#292727"
GRI = "#817B73"
ALB = "#FFFCF5"


class FereastraPrincipala:

    def __init__(self, username):

        self.username = username

        creeaza_tabele()
        importa_localuri(localuri)

        self.localuri = obtine_toate_localurile()
        self.localuri_afisate = self.localuri

        self.fereastra = ctk.CTk()
        self.fereastra.title("Bloom | Restaurant & Cafe Journal")
        self.fereastra.geometry("1150x750")
        self.fereastra.minsize(950, 650)
        self.fereastra.configure(fg_color=CREM)

        self.creeaza_interfata()
        self.afiseaza_localuri(self.localuri)

        self.fereastra.mainloop()

    # ---------------- INTERFATA ----------------

    def creeaza_interfata(self):

        # MENIU LATERAL
        self.meniu = ctk.CTkFrame(
            self.fereastra,
            width=220,
            fg_color=ALB,
            corner_radius=0
        )
        self.meniu.pack(side="left", fill="y")
        self.meniu.pack_propagate(False)

        ctk.CTkLabel(
            self.meniu,
            text="bloom",
            font=("Georgia", 42, "bold"),
            text_color=ROZ
        ).pack(pady=(35, 0))

        ctk.CTkLabel(
            self.meniu,
            text="RESTAURANT & CAFE JOURNAL",
            font=("Courier New", 10),
            text_color=VERDE
        ).pack(pady=(0, 40))

        self.buton_meniu("⌂   Home", self.afiseaza_home)
        self.buton_meniu("♡   Restaurants", self.afiseaza_restaurante)
        self.buton_meniu("☕   Cafés", self.afiseaza_cafenele)
        self.buton_meniu("♡   My favorites", self.afiseaza_favorite)

        ctk.CTkLabel(
            self.meniu,
            text="BEANS • PLACES • GOOD DAYS",
            font=("Courier New", 9),
            text_color=GRI
        ).pack(side="bottom", pady=25)

        # ZONA PRINCIPALA
        self.principal = ctk.CTkFrame(
            self.fereastra,
            fg_color=CREM,
            corner_radius=0
        )
        self.principal.pack(side="right", fill="both", expand=True)

        # HEADER
        self.header = ctk.CTkFrame(
            self.principal,
            fg_color=CREM
        )
        self.header.pack(fill="x", padx=35, pady=(25, 5))

        ctk.CTkLabel(
            self.header,
            text="Your little guide to good places",
            font=("Georgia", 25, "bold"),
            text_color=NEGRU
        ).pack(anchor="w")

        ctk.CTkLabel(
            self.header,
            text="Find a place. Make a memory.",
            font=("Courier New", 12),
            text_color=VERDE
        ).pack(anchor="w", pady=(3, 15))

        # SEARCH BAR
        self.cadru_cautare = ctk.CTkFrame(
            self.principal,
            fg_color=ALB,
            corner_radius=20
        )
        self.cadru_cautare.pack(fill="x", padx=35, pady=10)

        self.camp_cautare = ctk.CTkEntry(
            self.cadru_cautare,
            placeholder_text="Search your next favorite place...",
            height=45,
            fg_color=ALB,
            border_width=0,
            text_color=NEGRU,
            font=("Arial", 14)
        )
        self.camp_cautare.pack(
            side="left",
            fill="x",
            expand=True,
            padx=15,
            pady=8
        )

        ctk.CTkButton(
            self.cadru_cautare,
            text="Search",
            fg_color=ROZ,
            hover_color="#D83C7F",
            text_color="white",
            corner_radius=15,
            width=100,
            command=self.cauta_localuri
        ).pack(side="right", padx=10, pady=8)

        # TITLU LISTA
        self.titlu_lista = ctk.CTkLabel(
            self.principal,
            text="THE LITTLE COLLECTION",
            font=("Courier New", 13, "bold"),
            text_color=VERDE
        )
        self.titlu_lista.pack(anchor="w", padx=35, pady=(20, 10))

        # CARDURI
        self.lista_frame = ctk.CTkScrollableFrame(
            self.principal,
            fg_color=CREM,
            scrollbar_button_color=ROZ_DESCHIS,
            scrollbar_button_hover_color=ROZ
        )
        self.lista_frame.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0, 25)
        )

    def buton_meniu(self, text, comanda):

        ctk.CTkButton(
            self.meniu,
            text=text,
            height=45,
            fg_color="transparent",
            hover_color=ROZ_DESCHIS,
            text_color=NEGRU,
            font=("Arial", 14),
            anchor="w",
            corner_radius=12,
            command=comanda
        ).pack(fill="x", padx=18, pady=5)

    # ---------------- AFISARE LOCALURI ----------------

    def afiseaza_localuri(self, localuri):

        self.localuri_afisate = localuri

        for widget in self.lista_frame.winfo_children():
            widget.destroy()

        if not localuri:

            ctk.CTkLabel(
                self.lista_frame,
                text="No places found. Try another search!",
                font=("Georgia", 18),
                text_color=ROZ
            ).pack(pady=40)

            return

        for local in localuri:

            self.creeaza_card(local)

    def creeaza_card(self, local):

        card = ctk.CTkFrame(
            self.lista_frame,
            fg_color=ALB,
            corner_radius=20,
            border_width=1,
            border_color=ROZ_DESCHIS
        )
        card.pack(fill="x", pady=10, padx=5)

        continut = ctk.CTkFrame(card, fg_color="transparent")
        continut.pack(side="left", fill="both", expand=True, padx=20, pady=15)

        ctk.CTkLabel(
            continut,
            text=local["nume"],
            font=("Georgia", 22, "bold"),
            text_color=NEGRU
        ).pack(anchor="w")

        ctk.CTkLabel(
            continut,
            text=f"{local['categorie'].upper()}  •  {local['locatie']}",
            font=("Courier New", 11),
            text_color=VERDE
        ).pack(anchor="w", pady=4)

        ctk.CTkLabel(
            continut,
            text=f"{local['specific']}  |  {local['atmosfera']}",
            font=("Arial", 13),
            text_color=GRI
        ).pack(anchor="w")

        rating = calculeaza_rating_db(local["id"])

        if rating is None:
            rating_text = "☆ No reviews yet"
        else:
            rating_text = f"★ {rating} / 5"

        ctk.CTkLabel(
            continut,
            text=rating_text,
            font=("Arial", 13, "bold"),
            text_color=ROZ
        ).pack(anchor="w", pady=(8, 0))

        butoane = ctk.CTkFrame(card, fg_color="transparent")
        butoane.pack(side="right", padx=15)

        ctk.CTkButton(
            butoane,
            text="Details",
            width=95,
            fg_color=VERDE,
            hover_color="#405A47",
            corner_radius=12,
            command=lambda l=local: self.afiseaza_detalii(l)
        ).pack(pady=5)

        ctk.CTkButton(
            butoane,
            text="♡ Favorite",
            width=95,
            fg_color=ROZ,
            hover_color="#D83C7F",
            corner_radius=12,
            command=lambda l=local: self.adauga_la_favorite(l)
        ).pack(pady=5)

        ctk.CTkButton(
            butoane,
            text="Reviews",
            width=95,
            fg_color=ROZ_DESCHIS,
            hover_color="#E9B8CE",
            text_color=NEGRU,
            corner_radius=12,
            command=lambda l=local: self.afiseaza_reviewuri(l)
        ).pack(pady=5)


        ctk.CTkButton(
            butoane,
            text="Write review",
            width=95,
            fg_color=VERDE_DESCHIS,
            hover_color="#C5D8C0",
            text_color=NEGRU,
            corner_radius=12,
            command=lambda l=local: self.adauga_review_gui(l)
        ).pack(pady=5)

    # ---------------- NAVIGARE ----------------

    def afiseaza_home(self):

        self.titlu_lista.configure(text="THE LITTLE COLLECTION")
        self.afiseaza_localuri(self.localuri)

    def afiseaza_restaurante(self):

        restaurante = [
            local for local in self.localuri
            if local["categorie"].lower() == "restaurant"
        ]

        self.titlu_lista.configure(text="RESTAURANT JOURNAL")
        self.afiseaza_localuri(restaurante)

    def afiseaza_cafenele(self):

        cafenele = [
            local for local in self.localuri
            if local["categorie"].lower() == "cafenea"
        ]

        self.titlu_lista.configure(text="COFFEE JOURNAL")
        self.afiseaza_localuri(cafenele)

    def afiseaza_favorite(self):

        favorite = obtine_favorite(self.username)

        self.titlu_lista.configure(text="MY LITTLE FAVORITES")
        self.afiseaza_localuri(favorite)

    # ---------------- CAUTARE FUZZY ----------------

    def cauta_localuri(self):

        text = self.camp_cautare.get()

        rezultate = cauta_fuzzy(text, self.localuri)

        self.titlu_lista.configure(text="SEARCH RESULTS")
        self.afiseaza_localuri(rezultate)

    # ---------------- DETALII ----------------

    def afiseaza_detalii(self, local):

        fereastra_detalii = ctk.CTkToplevel(self.fereastra)
        fereastra_detalii.title(local["nume"])
        fereastra_detalii.geometry("450x500")
        fereastra_detalii.configure(fg_color=CREM)

        ctk.CTkLabel(
            fereastra_detalii,
            text=local["nume"],
            font=("Georgia", 28, "bold"),
            text_color=ROZ
        ).pack(pady=(25, 10))

        detalii = (
            f"Categorie: {local['categorie']}\n\n"
            f"Locatie: {local['locatie']}\n\n"
            f"Specific: {local['specific']}\n\n"
            f"Pret mediu: {local['pret_mediu']} lei\n\n"
            f"Atmosfera: {local['atmosfera']}\n\n"
            f"Program: {local['program']}"
        )

        ctk.CTkLabel(
            fereastra_detalii,
            text=detalii,
            font=("Arial", 15),
            text_color=NEGRU,
            justify="left"
        ).pack(padx=30, pady=15)

        rating = calculeaza_rating_db(local["id"])

        rating_text = (
            "Nu exista rating"
            if rating is None
            else f"★ Rating mediu: {rating} / 5"
        )

        ctk.CTkLabel(
            fereastra_detalii,
            text=rating_text,
            font=("Arial", 17, "bold"),
            text_color=ROZ
        ).pack(pady=10)


    def adauga_review_gui(self, local):

        fereastra_review = ctk.CTkToplevel(self.fereastra)
        fereastra_review.title("Bloom | Write a review")
        fereastra_review.geometry("450x500")
        fereastra_review.configure(fg_color=CREM)

        ctk.CTkLabel(
            fereastra_review,
            text="Share your experience",
            font=("Georgia", 25, "bold"),
            text_color=ROZ
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            fereastra_review,
            text=local["nume"],
            font=("Arial", 16),
            text_color=VERDE
        ).pack(pady=5)

        ctk.CTkLabel(
            fereastra_review,
            text="Your rating",
            font=("Arial", 14, "bold"),
            text_color=NEGRU
        ).pack(pady=(20, 5))

        nota = ctk.StringVar(value="5")

        ctk.CTkOptionMenu(
            fereastra_review,
            values=["1", "2", "3", "4", "5"],
            variable=nota,
            fg_color=VERDE,
            button_color=VERDE,
            button_hover_color="#405A47"
        ).pack(pady=10)

        ctk.CTkLabel(
            fereastra_review,
            text="Your thoughts",
            font=("Arial", 14, "bold"),
            text_color=NEGRU
        ).pack(pady=10)

        comentariu = ctk.CTkTextbox(
            fereastra_review,
            width=330,
            height=130,
            fg_color=ALB,
            text_color=NEGRU,
            corner_radius=12
        )
        comentariu.pack(pady=5)

        def salveaza_review():

            text = comentariu.get("1.0", "end").strip()

            if not text:
                messagebox.showwarning(
                    "Bloom",
                    "Please write a comment!"
                )
                return

            adauga_review_db(
                self.username,
                local["id"],
                int(nota.get()),
                text
            )

            messagebox.showinfo(
                "Bloom",
                "Your review has been saved!"
            )

            fereastra_review.destroy()

        ctk.CTkButton(
            fereastra_review,
            text="Save review ♡",
            fg_color=ROZ,
            hover_color="#D83C7F",
            width=180,
            height=40,
            corner_radius=15,
            command=salveaza_review
        ).pack(pady=20)

    # ---------------- FAVORITE ----------------

    def adauga_la_favorite(self, local):

        adauga_favorit(self.username, local["id"])

        messagebox.showinfo(
            "Bloom",
            f"{local['nume']} a fost adaugat la favorite!"
        )

    # ---------------- REVIEWURI ----------------

    def afiseaza_reviewuri(self, local):

        reviewuri = obtine_reviewuri_db(local["id"])

        fereastra_reviewuri = ctk.CTkToplevel(self.fereastra)
        fereastra_reviewuri.title("Bloom | Reviews")
        fereastra_reviewuri.geometry("600x450")
        fereastra_reviewuri.configure(fg_color=CREM)

        ctk.CTkLabel(
            fereastra_reviewuri,
            text=f"Reviews for {local['nume']}",
            font=("Georgia", 24, "bold"),
            text_color=ROZ
        ).pack(pady=20)

        lista = ctk.CTkScrollableFrame(
            fereastra_reviewuri,
            fg_color=ALB,
            corner_radius=15
        )
        lista.pack(fill="both", expand=True, padx=20, pady=15)

        if not reviewuri:

            ctk.CTkLabel(
                lista,
                text="No reviews yet. Be the first!",
                font=("Georgia", 16),
                text_color=VERDE
            ).pack(pady=25)

        for review in reviewuri:

            ctk.CTkLabel(
                lista,
                text=(
                    f"♡ {review['username']}  |  ★ {review['nota']}/5\n"
                    f"{review['comentariu']}\n"
                    f"{review['data']}"
                ),
                font=("Arial", 14),
                text_color=NEGRU,
                justify="left",
                anchor="w"
            ).pack(fill="x", padx=15, pady=10)


if __name__ == "__main__":
    FereastraPrincipala("alexia")
