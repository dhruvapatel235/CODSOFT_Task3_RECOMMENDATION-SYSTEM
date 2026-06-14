import customtkinter as ctk

from utils.favorites import load_favorites
from components.recommendation_card import RecommendationCard


class FavoritesPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        
        super().__init__(
            parent,
            fg_color="#0B0F14"
        )

        self.app = app

        self.title = ctk.CTkLabel(
            self,
            text="Favorites",
            font=("Segoe UI", 32, "bold")
        )

        self.title.pack(
            pady=(30, 20)
        )

        self.movies_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.movies_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        self.refresh()

    def refresh(self):

        for widget in self.movies_frame.winfo_children():
            widget.destroy()

        favorites = load_favorites()

        if not favorites:

            ctk.CTkLabel(
                self.movies_frame,
                text="No favorites yet."
            ).pack(pady=30)

            return

        for movie in favorites:

            card = RecommendationCard(
                self.movies_frame,
                self.app,
                movie,
                "Favorite"
            )

            card.pack(
                side="left",
                padx=12,
                pady=15
            )