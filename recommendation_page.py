import customtkinter as ctk

from engine.recommender import MovieRecommender
from components.recommendation_card import RecommendationCard


class RecommendationPage(ctk.CTkFrame):

    def __init__(self, parent, app):
        super().__init__(
            parent,
            fg_color="#0B0F14"
        )

        self.app = app
        self.engine = MovieRecommender()

        self.current_suggestions = []
        self.selected_index = -1

        self.build()

    def build(self):

        top = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=30,
            pady=20
        )

        title = ctk.CTkLabel(
            top,
            text="Find Your Next Favorite Movie",
            font=("Segoe UI", 30, "bold")
        )

        title.pack(
            pady=(10, 10)
        )

        self.search_entry = ctk.CTkEntry(
            top,
            width=500,
            height=45,
            placeholder_text="Enter movie name..."
        )

        self.search_entry.pack(
            pady=10
        )

        self.suggestions_frame = ctk.CTkFrame(
            top,
            width=500,
            height=180,
            fg_color="#18212B",
            corner_radius=15
        )

        self.suggestions_frame.pack_forget()

        search_btn = ctk.CTkButton(
            top,
            text="Recommend",
            width=180,
            height=45,
            command=self.search_movie
        )

        search_btn.pack(
            pady=10
        )

        self.status = ctk.CTkLabel(
            top,
            text="",
            font=("Segoe UI", 15)
        )

        self.status.pack(
            pady=(5, 20)
        )

        self.results_container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent"
        )

        self.results_container.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        self.results_frame = ctk.CTkFrame(
            self.results_container,
            fg_color="transparent"
        )

        self.results_frame.pack(
            fill="both",
            expand=True
        )

        self.search_entry.bind(
            "<KeyRelease>",
            self.on_key_release
        )

        self.search_entry.bind(
            "<Down>",
            self.navigate_down
        )

        self.search_entry.bind(
            "<Up>",
            self.navigate_up
        )

        self.search_entry.bind(
            "<Return>",
            self.handle_enter
        )

    def clear_results(self):

        for widget in self.results_frame.winfo_children():
            widget.destroy()

    def search_movie(self):
        
        self.clear_suggestions()

        movie = self.search_entry.get().strip()

        if not movie:
            self.status.configure(
                text="Please enter a movie name.",
                text_color="red"
            )
            return

        self.clear_results()

        result = self.engine.recommend(movie)

        if result["success"]:

            self.status.configure(
                text=f"Recommendations based on '{movie}'",
                text_color="#C9A227"
            )

            for i in range(4):
                self.results_frame.grid_columnconfigure(
                    i,
                    weight=1
                )

            for index, rec in enumerate(result["recommendations"]):

                card = RecommendationCard(
                    self.results_frame,
                    self.app,
                    rec["title"],
                    rec["similarity"]
                )

                columns = 4

                row = index // columns
                col = index % columns

                card.grid(
                    row=row,
                    column=col,
                    padx=15,
                    pady=15,
                    sticky="n"
                )

        else:

            message = result["message"]

            suggestions = result["suggestions"]

            if suggestions:

                message += "\nDid you mean:\n"

                for s in suggestions:
                    message += f"• {s}\n"

            self.status.configure(
                text=message,
                text_color="red"
            )

    def clear_suggestions(self):

        self.current_suggestions = []
        self.selected_index = -1

        if not hasattr(self, "suggestions_frame"):
            return

        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()

        self.suggestions_frame.pack_forget()

    def fill_search(self, movie):

        self.search_entry.delete(0, "end")
        self.search_entry.insert(0, movie)

        self.clear_suggestions()

        self.search_movie()

    def show_suggestions(self):

        query = self.search_entry.get()

        self.clear_suggestions()

        if len(query.strip()) < 2:
            return

        suggestions = self.engine.autocomplete(query)

        if not suggestions:
            return

        self.current_suggestions = suggestions

        self.suggestions_frame.pack(
            after=self.search_entry,
            pady=(0,10)
        )

        self.refresh_dropdown()

    def on_key_release(self, event=None):

        ignored = [
            "Up",
            "Down",
            "Return"
        ]

        if event and event.keysym in ignored:
            return

        self.show_suggestions()

    def refresh_dropdown(self):

        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()

        for index, movie in enumerate(
                self.current_suggestions):

            selected = (
                index == self.selected_index
            )

            fg = "#C9A227" if selected else "#273341"
            txt = "black" if selected else "white"

            btn = ctk.CTkButton(
                self.suggestions_frame,
                text=f"🔍 {movie}",
                anchor="w",
                fg_color=fg,
                hover_color="#C9A227",
                text_color=txt,
                command=lambda m=movie:
                self.fill_search(m)
            )

            btn.pack(
                fill="x",
                padx=5,
                pady=2
            )

    def navigate_down(self, event=None):

        if not self.current_suggestions:
            return

        self.selected_index += 1

        if self.selected_index >= len(
                self.current_suggestions):
            self.selected_index = 0

        self.refresh_dropdown()

    def navigate_up(self, event=None):

        if not self.current_suggestions:
            return

        self.selected_index -= 1

        if self.selected_index < 0:
            self.selected_index = (
                len(self.current_suggestions) - 1
            )

        self.refresh_dropdown()

    def handle_enter(self, event=None):

        if (
            self.current_suggestions
            and self.selected_index >= 0
        ):
            movie = self.current_suggestions[
                self.selected_index
            ]

            self.fill_search(movie)

        else:
            self.search_movie()