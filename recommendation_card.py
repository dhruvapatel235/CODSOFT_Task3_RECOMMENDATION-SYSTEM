import customtkinter as ctk

from utils.favorites import (
    load_favorites,
    add_favorite,
    remove_favorite
)

class RecommendationCard(ctk.CTkFrame):

    def __init__(self, parent, app, movie, similarity):
        super().__init__(
            parent,
            width=250,
            height=360,
            corner_radius=18,
            fg_color=("#FFFFFF", "#18212B")
        )

        self.pack_propagate(False)

        # Poster area
        self.poster = ctk.CTkFrame(
            self,
            height=140,
            fg_color=("#EAEAEA", "#273341"),
            corner_radius=15
        )

        self.poster.pack(
            fill="x",
            padx=12,
            pady=(12, 10)
        )

        # Movie title
        self.title = ctk.CTkLabel(
            self,
            text=movie,
            font=("Segoe UI", 16, "bold"),
            wraplength=180,
            justify="center"
        )

        self.title.pack(
            padx=10,
            pady=(0, 5), 
            fill="x"
        )

        self.title.configure(height=60)

        # Similarity / Status text
        if isinstance(similarity, str):
            similarity_text = similarity
        else:
            similarity_text = f"{similarity}%"

        self.similarity = ctk.CTkLabel(
            self,
            text=similarity_text,
            font=("Segoe UI", 14),
            text_color="#C9A227"
        )

        self.similarity.pack()

        self.favorite_btn = ctk.CTkButton(
            self,
            text="♡",
            width=40,
            height=40,
            corner_radius=20,
            fg_color="#C9A227",
            hover_color="#D4AF37",
            text_color="black",
            font=("Segoe UI", 18),
            command=self.toggle_favorite
        )

        self.favorite_btn.pack(
            pady=(10, 15)
        )

        # Hover effect
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

        for widget in self.winfo_children():
            widget.bind("<Enter>", self.on_enter)
            widget.bind("<Leave>", self.on_leave)

        self.app = app

        self.movie = movie

        if movie in load_favorites():
            self.favorite_btn.configure(
                text="❤️"
            )

    def toggle_favorite(self):

        favorites = load_favorites()

        if self.movie in favorites:

            remove_favorite(self.movie)

            self.favorite_btn.configure(
                text="♡"
            )

        else:

            add_favorite(self.movie)

            self.favorite_btn.configure(
                text="❤️"
            )

        # refresh favorites page
        self.app.pages["favorites"].refresh()

        # refresh recommendation page if visible
        if self.app.pages["recommend"].winfo_ismapped():
            self.app.pages["recommend"].search_movie()

    def on_enter(self, event=None):

        self.configure(
            fg_color="#223040"
        )

    def on_leave(self, event=None):

        self.configure(
            fg_color=("#FFFFFF", "#18212B")
        )