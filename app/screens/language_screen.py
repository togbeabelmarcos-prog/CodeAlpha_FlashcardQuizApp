import tkinter as tk
from ..theme import FONT


def build(app):
    root = app.container
    frame = tk.Frame(root, bg='#6366F1')
    frame.pack(fill='both', expand=True)

    center = tk.Frame(frame, bg='#6366F1')
    center.place(relx=0.5, rely=0.5, anchor='center')

    icon_circle = tk.Label(center, text='🗂', font=(FONT, 48), bg='#7C7FF2', fg='white',
                            width=3, height=1)
    icon_circle.pack(pady=(0, 24))

    tk.Label(center, text='Select Language', font=(FONT, 22, 'bold'),
              bg='#6366F1', fg='white').pack()
    tk.Label(center, text='Choisir une langue', font=(FONT, 15),
              bg='#6366F1', fg='#E0E1FA').pack(pady=(4, 32))

    def choose(code):
        app.set_language(code)
        app.show_home()

    def lang_button(parent, flag, label, code):
        btn = tk.Button(
            parent, text=f"{flag}   {label}", font=(FONT, 13, 'bold'),
            bg='white', fg='#1F2937', activebackground='#F0F0F5',
            relief='flat', bd=0, padx=32, pady=16, cursor='hand2',
            command=lambda: choose(code),
        )
        btn.pack(fill='x', pady=8)
        return btn

    btn_wrap = tk.Frame(center, bg='#6366F1')
    btn_wrap.pack(fill='x')
    lang_button(btn_wrap, '🇬🇧', 'English', 'en')
    lang_button(btn_wrap, '🇫🇷', 'Français', 'fr')
