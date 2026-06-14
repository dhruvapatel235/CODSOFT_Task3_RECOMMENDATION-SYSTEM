import customtkinter as ctk


class AboutPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(
            parent,
            fg_color="#0B0F14"
        )

        ctk.CTkLabel(
            self,
            text="About CineMatch",
            font=("Segoe UI", 32, "bold")
        ).pack(
            pady=40
        )

        info = """
Advanced Movie Recommendation System

Built With:
• CustomTkinter
• Scikit-Learn
• Pandas
• TMDB Dataset

Developed for CODSOFT
"""

        ctk.CTkLabel(
            self,
            text=info,
            justify="left",
            font=("Segoe UI", 18)
        ).pack()