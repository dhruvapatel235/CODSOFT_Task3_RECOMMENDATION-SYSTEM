import customtkinter as ctk


class HeroBanner(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(
            parent,
            height=220,
            corner_radius=25,
            fg_color=("white", "#18212B")
        )

        self.pack_propagate(False)

        title = ctk.CTkLabel(
            self,
            text="Discover Your Next Favorite Movie",
            font=("Segoe UI", 34, "bold")
        )

        title.pack(
            anchor="w",
            padx=40,
            pady=(40, 10)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Smart recommendations tailored for you.",
            font=("Segoe UI", 18),
            text_color=("gray30", "#B5BBC5")
        )

        subtitle.pack(
            anchor="w",
            padx=40
        )

        explore_btn = ctk.CTkButton(
            self,
            text="Start Exploring",
            width=160,
            height=45,
            corner_radius=12,
            command=lambda: app.show_page("recommend")
        )

        explore_btn.pack(
            anchor="w",
            padx=40,
            pady=30
        )