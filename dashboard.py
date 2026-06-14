import customtkinter as ctk

from components.hero_banner import HeroBanner
from components.section_header import SectionHeader
from utils.favorites import load_favorites
from components.recommendation_card import RecommendationCard

class Dashboard(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(
            parent,
            fg_color="#0B0F14"
        )

        self.app = app

        self.container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )

        self.container.pack(
            fill="both",
            expand=True
        )

        self.build()

    def build(self):

        HeroBanner(self.container, self.app).pack(
            fill="x",
            padx=30,
            pady=30
        )

        SectionHeader(
            self.container,
            "Featured"
        ).pack(
            fill="x"
        )

        featured = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )

        featured.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )
        for i in range(4):
            featured.grid_columnconfigure(
                i,
                weight=1,
                uniform="cards"
            )

        sample_movies = [
            "Avatar",
            "Interstellar",
            "Inception",
            "The Dark Knight",
            "Titanic",
            "The Matrix"
        ]

        for index, movie in enumerate(sample_movies):

            card = RecommendationCard(
                featured,
                self.app,
                movie,
                "Recommended"
            )

            columns = 4

            row = index // columns
            col = index % columns

            card.grid(
                row=row,
                column=col,
                padx=20,
                pady=20,
                sticky="nsew"
            )

    def refresh(self):

        for widget in self.container.winfo_children():
            widget.destroy()

        self.build()