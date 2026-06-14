import customtkinter as ctk

from components.sidebar import Sidebar
from screens.dashboard import Dashboard
from screens.favorites_page import FavoritesPage
from screens.about_page import AboutPage
from screens.recommendation_page import RecommendationPage


class CineMatch(ctk.CTk):

    def __init__(self):
        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.is_dark = True

        self.title("CineMatch")

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        # Use about 90% of the screen
        width = int(screen_width * 0.9)
        height = int(screen_height * 0.9)

        # Center the window
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2

        self.geometry(f"{width}x{height}+{x}+{y}")
        self.minsize(1000, 600)

        self.after(100, lambda: self.state("zoomed"))

        self.configure(
            fg_color="#0B0F14"
        )

        self.grid_columnconfigure(
            0,
            minsize=240,
            weight=0    
        )

        self.grid_columnconfigure(
            1,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=1
        )

        self.sidebar = Sidebar(
            self,
            self
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.content = ctk.CTkFrame(
            self,
            fg_color="#0B0F14"
        )

        self.content.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        self.content.grid_rowconfigure(
            0,
            weight=1
        )

        self.content.grid_columnconfigure(
            0,
            weight=1
        )

        self.pages = {
            "dashboard": Dashboard(
                self.content,
                self
            ),
            "recommend": RecommendationPage(
                self.content,
                self
            ),
            "favorites": FavoritesPage(
                self.content,
                self
            ),
            "about": AboutPage(
                self.content,
                self
            )
        }

        self.show_page(
            "dashboard"
        )

    def show_page(self, page):

        for p in self.pages.values():
            p.grid_forget()

        if hasattr(self.pages[page], "refresh"):
            self.pages[page].refresh()

        self.pages[page].grid(
            row=0,
            column=0,
            sticky="nsew"
        )

    def apply_theme(self):

        if self.is_dark:
            bg = "#0B0F14"
            panel = "#18212B"

        else:
            bg = "#F4F4F4"
            panel = "#FFFFFF"

        self.configure(fg_color=bg)

        self.content.configure(
            fg_color=bg
        )

        self.sidebar.configure(
            fg_color=panel
        )

        for page in self.pages.values():

            page.configure(
                fg_color=bg
            )

            if hasattr(page, "container"):
                page.container.configure(
                    fg_color=bg
                )

                for widget in page.container.winfo_children():

                    try:

                        if isinstance(widget, ctk.CTkFrame):
                            widget.configure(
                                fg_color=panel
                            )

                    except:
                        pass

if __name__ == "__main__":
    app = CineMatch()
    app.mainloop()