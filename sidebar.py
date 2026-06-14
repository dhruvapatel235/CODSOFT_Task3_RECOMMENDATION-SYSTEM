import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(
            parent,
            width=240,
            fg_color="#10141A",
            corner_radius=0
        )

        self.app = app
        self.expanded = True

        self.build()

    def build(self):

        self.brand = ctk.CTkLabel(
            self,
            text="CINEMATCH",
            font=("Segoe UI", 28, "bold")
        )

        self.brand.pack(
            pady=(35, 50)
        )

        nav_items = [
            ("🏠 Home", "dashboard"),
            ("🔍 Recommend", "recommend"),
            ("⭐ Favorites", "favorites"),
            ("ℹ About", "about")
        ]

        self.nav_buttons = []

        for text, page in nav_items:

            btn = ctk.CTkButton(
                self,
                text=text,
                height=45,
                anchor="w",
                corner_radius=12,
                command=lambda p=page:
                self.app.show_page(p)
            )

            btn.pack(
                fill="x",
                padx=15,
                pady=8
            )

            self.nav_buttons.append(btn)

        self.theme_switch = ctk.CTkSwitch(
            self,
            text="Light Mode",
            command=self.change_theme
        )

        self.theme_switch.pack(
            side="bottom",
            pady=20
        )

    def change_theme(self):

        self.app.is_dark = not self.app.is_dark

        if self.app.is_dark:
            ctk.set_appearance_mode("dark")
            self.theme_switch.configure(text="Light Mode")
        else:
            ctk.set_appearance_mode("light")
            self.theme_switch.configure(text="Dark Mode")

        self.app.apply_theme()