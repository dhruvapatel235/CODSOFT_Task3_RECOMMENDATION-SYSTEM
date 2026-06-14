import customtkinter as ctk


class SectionHeader(ctk.CTkFrame):
    def __init__(self, parent, title):
        super().__init__(
            parent,
            fg_color="transparent"
        )

        label = ctk.CTkLabel(
            self,
            text=title,
            font=("Segoe UI", 24, "bold")
        )

        label.pack(
            anchor="w",
            padx=20,
            pady=10
        )