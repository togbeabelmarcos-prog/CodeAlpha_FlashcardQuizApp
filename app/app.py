import tkinter as tk
from tkinter import ttk

from . import settings
from . import strings
from .db import Database
from .theme import get_theme, FONT


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flashcard App")
        self.geometry("500x820")
        self.minsize(360, 560)

        style = ttk.Style(self)
        try:
            style.theme_use('clam')
        except tk.TclError:
            pass

        self.db = Database()
        if not self.db.get_all_decks():
            from . import seed_data
            seed_data.populate(self.db)

        self.dark_mode = settings.get_dark_mode()

        lang = settings.get_language()
        self.language_chosen = lang is not None
        strings.set_lang(lang or 'en')

        self.container = tk.Frame(self)
        self.container.pack(fill='both', expand=True)

        self._last_builder = None
        self._apply_bg()

        self.protocol("WM_DELETE_WINDOW", self._on_close)

        # Lazy import to avoid circular imports
        from .screens import language_screen, home_screen
        self._screens = {}
        import importlib
        for name in ("language_screen", "home_screen", "deck_form_screen",
                     "deck_detail_screen", "card_form_screen", "settings_screen"):
            self._screens[name] = importlib.import_module(f".screens.{name}", package="app")

        if self.language_chosen:
            self.show_home()
        else:
            self.show_language()

    # ===== Theme helpers =====
    def theme(self):
        return get_theme(self.dark_mode)

    def _apply_bg(self):
        self.configure(bg=self.theme()['bg'])
        self.container.configure(bg=self.theme()['bg'])

    def toggle_dark_mode(self, value: bool):
        self.dark_mode = value
        settings.set_dark_mode(value)
        self._apply_bg()
        self._rerender()

    def set_language(self, code: str):
        strings.set_lang(code)
        settings.set_language(code)
        self.language_chosen = True

    # ===== Navigation =====
    def clear_container(self):
        for w in self.container.winfo_children():
            w.destroy()

    def _rerender(self):
        if self._last_builder:
            self.clear_container()
            self._last_builder()

    def show_language(self):
        def build():
            self._screens["language_screen"].build(self)
        self._last_builder = build
        self.clear_container()
        build()

    def show_home(self):
        def build():
            self._screens["home_screen"].build(self)
        self._last_builder = build
        self.clear_container()
        build()

    def show_deck_form(self, deck=None):
        def build():
            self._screens["deck_form_screen"].build(self, deck)
        self._last_builder = build
        self.clear_container()
        build()

    def show_deck_detail(self, deck):
        def build():
            self._screens["deck_detail_screen"].build(self, deck)
        self._last_builder = build
        self.clear_container()
        build()

    def show_card_form(self, deck_id, card=None, on_done=None):
        def build():
            self._screens["card_form_screen"].build(self, deck_id, card, on_done)
        self._last_builder = build
        self.clear_container()
        build()

    def show_settings(self):
        def build():
            self._screens["settings_screen"].build(self)
        self._last_builder = build
        self.clear_container()
        build()

    # ===== Utilities =====
    def flash(self, message: str):
        th = self.theme()
        lbl = tk.Label(
            self, text=message, bg='#111827', fg='white',
            font=(FONT, 10, 'bold'), padx=16, pady=8,
        )
        lbl.place(relx=0.5, rely=0.96, anchor='s')
        self.after(1600, lambda: lbl.destroy() if lbl.winfo_exists() else None)

    def _on_close(self):
        try:
            self.db.close()
        finally:
            self.destroy()
