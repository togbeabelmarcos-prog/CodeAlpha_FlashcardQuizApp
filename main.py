"""
Flashcard App — Python Edition
Application de cartes mémo (flashcards) en Tkinter + SQLite.

Lancement :
    python main.py
"""
from app.app import App


def main():
    app = App()
    app.mainloop()


if __name__ == '__main__':
    main()
