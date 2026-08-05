import tkinter as tk
from tkinter import messagebox

from .. import settings, strings
from ..strings import t
from ..theme import FONT
from ..widgets import ScrollableFrame, button


def build(app):
    th = app.theme()
    root = app.container
    root.configure(bg=th['bg'])

    header = tk.Frame(root, bg=th['bg'])
    header.pack(fill='x', padx=20, pady=(20, 12))
    tk.Button(header, text='←', font=(FONT, 14), bg=th['bg'], fg=th['text'],
              relief='flat', bd=0, cursor='hand2', command=app.show_home).pack(side='left')
    tk.Label(header, text=t('settings'), font=(FONT, 16, 'bold'),
              bg=th['bg'], fg=th['text']).pack(side='left', padx=10)

    scroll = ScrollableFrame(root, bg=th['bg'])
    scroll.pack(fill='both', expand=True, padx=20)
    body = scroll.inner

    def section(title):
        tk.Label(body, text=title, font=(FONT, 11, 'bold'), bg=th['bg'],
                  fg=th['text']).pack(anchor='w', pady=(16, 8))

    def card(**kw):
        f = tk.Frame(body, bg=th['surface'], highlightbackground=th['border'],
                     highlightthickness=1)
        f.pack(fill='x', **kw)
        return f

    # ---- Appearance ----
    section(t('appearance'))
    appearance_card = card()
    row = tk.Frame(appearance_card, bg=th['surface'])
    row.pack(fill='x', padx=14, pady=12)

    dark_var = tk.BooleanVar(value=app.dark_mode)

    def on_toggle_dark():
        app.toggle_dark_mode(dark_var.get())

    tk.Checkbutton(row, variable=dark_var, command=on_toggle_dark, bg=th['surface'],
                   activebackground=th['surface'], selectcolor=th['bg']).pack(side='right')

    text_col = tk.Frame(row, bg=th['surface'])
    text_col.pack(side='left', fill='x', expand=True)
    tk.Label(text_col, text=t('darkMode'), font=(FONT, 11, 'bold'),
              bg=th['surface'], fg=th['text']).pack(anchor='w')
    tk.Label(text_col, text=t('darkModeDesc'), font=(FONT, 9),
              bg=th['surface'], fg=th['text_secondary']).pack(anchor='w')

    # ---- Language ----
    section(t('language'))
    lang_card = card()
    lang_var = tk.StringVar(value=strings.current_lang())

    def change_lang(code):
        lang_var.set(code)
        app.set_language(code)
        app.show_settings()

    for code, label in (('en', '🇬🇧  English'), ('fr', '🇫🇷  Français')):
        r = tk.Radiobutton(
            lang_card, text=label, variable=lang_var, value=code,
            command=lambda c=code: change_lang(c), bg=th['surface'], fg=th['text'],
            activebackground=th['surface'], selectcolor=th['bg'], font=(FONT, 11),
            anchor='w', padx=14, pady=10,
        )
        r.pack(fill='x')

    # ---- Data ----
    section(t('dataSection'))
    demo_card = card()

    def load_demo_content():
        from .. import seed_data
        added = seed_data.populate_missing(app.db)
        if added > 0:
            app.flash(t('demoContentAdded').replace('{n}', str(added)))
        else:
            app.flash(t('demoContentNoneToAdd'))
        app.show_settings()

    demo_row = tk.Frame(demo_card, bg=th['surface'], cursor='hand2')
    demo_row.pack(fill='x', padx=14, pady=12)
    demo_row.bind('<Button-1>', lambda e: load_demo_content())
    demo_title = tk.Label(demo_row, text=f"📚  {t('loadDemoContent')}", font=(FONT, 11, 'bold'),
                           bg=th['surface'], fg=th['primary'], anchor='w')
    demo_title.pack(fill='x')
    demo_title.bind('<Button-1>', lambda e: load_demo_content())
    demo_desc = tk.Label(demo_row, text=t('loadDemoContentDesc'), font=(FONT, 9),
                          bg=th['surface'], fg=th['text_secondary'], anchor='w', wraplength=380,
                          justify='left')
    demo_desc.pack(fill='x')
    demo_desc.bind('<Button-1>', lambda e: load_demo_content())

    data_card = card()

    def confirm_reset():
        if messagebox.askyesno(t('resetDataConfirm'), t('resetDataDesc')):
            app.db.wipe_all_data()
            settings.reset_streak()
            app.flash(t('dataReset'))
            app.show_settings()

    reset_row = tk.Frame(data_card, bg=th['surface'], cursor='hand2')
    reset_row.pack(fill='x', padx=14, pady=12)
    reset_row.bind('<Button-1>', lambda e: confirm_reset())
    title_lbl = tk.Label(reset_row, text=t('resetData'), font=(FONT, 11, 'bold'),
                          bg=th['surface'], fg=th['error'], anchor='w')
    title_lbl.pack(fill='x')
    title_lbl.bind('<Button-1>', lambda e: confirm_reset())
    desc_lbl = tk.Label(reset_row, text=t('resetDataDesc'), font=(FONT, 9),
                         bg=th['surface'], fg=th['text_secondary'], anchor='w', wraplength=380,
                         justify='left')
    desc_lbl.pack(fill='x')
    desc_lbl.bind('<Button-1>', lambda e: confirm_reset())

    # ---- About ----
    section(t('about'))
    about_card = card(pady=(0, 20))
    about_inner = tk.Frame(about_card, bg=th['surface'])
    about_inner.pack(fill='x', padx=14, pady=12)
    tk.Label(about_inner, text=t('appTitle'), font=(FONT, 11, 'bold'),
              bg=th['surface'], fg=th['text']).pack(anchor='w')
    tk.Label(about_inner, text=f"{t('version')} 1.0.0 — Python Edition", font=(FONT, 9),
              bg=th['surface'], fg=th['text_secondary']).pack(anchor='w')
