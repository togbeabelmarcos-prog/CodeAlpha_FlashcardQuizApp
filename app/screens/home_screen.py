import tkinter as tk
from tkinter import ttk, messagebox

from .. import settings
from ..strings import t
from ..theme import FONT, deck_progress_style
from ..widgets import ScrollableFrame, button


def build(app):
    th = app.theme()
    root = app.container
    root.configure(bg=th['bg'])

    decks = app.db.get_all_decks()
    deck_data = []
    for d in decks:
        count = app.db.get_card_count(d.id)
        mastered = app.db.get_mastered_count(d.id)
        deck_data.append({'deck': d, 'count': count, 'mastered': mastered})

    total_cards = app.db.get_total_card_count()
    total_mastered = app.db.get_total_mastered_count()
    streak = settings.get_streak()

    # ---- Header ----
    header = tk.Frame(root, bg=th['bg'])
    header.pack(fill='x', padx=20, pady=(20, 8))
    tk.Label(header, text=t('homeTitle'), font=(FONT, 22, 'bold'),
              bg=th['bg'], fg=th['text']).pack(side='left')
    tk.Button(header, text='⚙', font=(FONT, 16), bg=th['bg'], fg=th['text'],
              relief='flat', bd=0, cursor='hand2', activebackground=th['bg'],
              command=app.show_settings).pack(side='right')

    # ---- Floating "new deck" button (packed before body so it stays at bottom) ----
    fab = button(root, f"＋  {t('newDeck')}", lambda: app.show_deck_form(),
                 bg=th['primary'], font_size=12)
    fab.pack(side='bottom', fill='x', padx=20, pady=16)

    # ---- Scrollable body ----
    body = ScrollableFrame(root, bg=th['bg'])
    body.pack(fill='both', expand=True, padx=20)
    content = body.inner

    if deck_data:
        _build_stats_card(content, th, deck_data, total_cards, total_mastered, streak)

        search_var = tk.StringVar()
        sort_var = tk.StringVar(value=t('sortByDate'))

        search_row = tk.Frame(content, bg=th['bg'])
        search_row.pack(fill='x', pady=(16, 8))

        sort_options = [t('sortByDate'), t('sortByName'), t('sortByProgress')]
        combo = ttk.Combobox(search_row, textvariable=sort_var, values=sort_options,
                              state='readonly', width=11, font=(FONT, 10))
        combo.pack(side='right')

        entry = tk.Entry(search_row, textvariable=search_var, font=(FONT, 11),
                          bg=th['surface'], fg=th['text'], relief='flat',
                          insertbackground=th['text'])
        entry.pack(side='left', fill='x', expand=True, ipady=6, padx=(0, 8))
        _placeholder(entry, t('searchDecks'), th)

        list_container = tk.Frame(content, bg=th['bg'])
        list_container.pack(fill='both', expand=True, pady=(4, 0))

        def render_list(*_):
            for w in list_container.winfo_children():
                w.destroy()
            query = search_var.get().strip().lower()
            if query and query != t('searchDecks').lower():
                filtered = [d for d in deck_data if query in d['deck'].name.lower()]
            else:
                filtered = list(deck_data)

            choice = sort_var.get()
            if choice == t('sortByName'):
                filtered.sort(key=lambda d: d['deck'].name.lower())
            elif choice == t('sortByProgress'):
                filtered.sort(key=lambda d: (d['mastered'] / d['count'] if d['count'] else 0),
                              reverse=True)
            else:
                filtered.sort(key=lambda d: d['deck'].created_at, reverse=True)

            if not filtered:
                empty_query = query and query != t('searchDecks').lower()
                tk.Label(list_container,
                         text=t('noResults') if empty_query else t('noDecks'),
                         font=(FONT, 13, 'bold'), bg=th['bg'], fg=th['text']).pack(pady=(40, 4))
                tk.Label(list_container,
                         text=t('noResultsDesc') if empty_query else t('noDecksDesc'),
                         font=(FONT, 10), bg=th['bg'], fg=th['text_secondary']).pack()
                return

            for item in filtered:
                _build_deck_card(list_container, app, th, item)

        search_var.trace_add('write', render_list)
        combo.bind('<<ComboboxSelected>>', render_list)
        render_list()
    else:
        empty = tk.Frame(content, bg=th['bg'])
        empty.pack(fill='both', expand=True, pady=80)
        tk.Label(empty, text='📚', font=(FONT, 48), bg=th['bg']).pack()
        tk.Label(empty, text=t('noDecks'), font=(FONT, 15, 'bold'),
                  bg=th['bg'], fg=th['text']).pack(pady=(12, 4))
        tk.Label(empty, text=t('noDecksDesc'), font=(FONT, 10),
                  bg=th['bg'], fg=th['text_secondary']).pack()


def _placeholder(entry, text, th):
    """Simple placeholder behaviour for a tk.Entry."""
    entry.insert(0, text)
    entry.configure(fg=th['text_hint'])

    def on_focus_in(_):
        if entry.get() == text:
            entry.delete(0, 'end')
            entry.configure(fg=th['text'])

    def on_focus_out(_):
        if not entry.get():
            entry.insert(0, text)
            entry.configure(fg=th['text_hint'])

    entry.bind('<FocusIn>', on_focus_in)
    entry.bind('<FocusOut>', on_focus_out)


def _build_stats_card(parent, th, deck_data, total_cards, total_mastered, streak):
    card = tk.Frame(parent, bg=th['primary'])
    card.pack(fill='x', pady=(4, 0))
    inner = tk.Frame(card, bg=th['primary'])
    inner.pack(fill='x', padx=20, pady=18)

    tk.Label(inner, text=t('yourStats'), font=(FONT, 12, 'bold'),
              bg=th['primary'], fg='white').pack(anchor='w', pady=(0, 12))

    stats_row = tk.Frame(inner, bg=th['primary'])
    stats_row.pack(fill='x')

    percent = f"{round((total_mastered / total_cards) * 100) if total_cards else 0}%"
    items = [
        (str(len(deck_data)), t('totalDecks')),
        (str(total_cards), t('totalCards')),
        (percent, t('overallProgress')),
        (f"{streak} 🔥", t('dayStreak')),
    ]
    for i, (value, label) in enumerate(items):
        col = tk.Frame(stats_row, bg=th['primary'])
        col.pack(side='left', expand=True)
        tk.Label(col, text=value, font=(FONT, 15, 'bold'), bg=th['primary'], fg='white').pack()
        tk.Label(col, text=label, font=(FONT, 8), bg=th['primary'], fg='#E0E1FA').pack()


def _build_deck_card(parent, app, th, item):
    deck = item['deck']
    count = item['count']
    mastered = item['mastered']
    progress = (mastered / count) if count else 0.0
    is_complete = count > 0 and progress >= 1.0
    color = deck.color

    card = tk.Frame(parent, bg=th['surface'], highlightbackground=th['border'],
                     highlightthickness=1, cursor='hand2')
    card.pack(fill='x', pady=6)
    inner = tk.Frame(card, bg=th['surface'])
    inner.pack(fill='x', padx=14, pady=14)

    top_row = tk.Frame(inner, bg=th['surface'])
    top_row.pack(fill='x')

    icon_lbl = tk.Label(top_row, text=deck.icon, font=(FONT, 20), bg=th['surface'])
    icon_lbl.pack(side='left', padx=(0, 10))

    def edit_deck():
        app.show_deck_form(deck)

    def delete_deck():
        if messagebox.askyesno(t('deleteDeck'), t('deleteDeckDesc')):
            app.db.delete_deck(deck.id)
            app.flash(t('deckDeleted'))
            app.show_home()

    # Fixed-width buttons packed BEFORE the expandable text column so they
    # always keep their reserved space, no matter the window width.
    tk.Button(top_row, text='✎', font=(FONT, 10), bg=th['surface'], fg=th['text_secondary'],
              relief='flat', bd=0, cursor='hand2', command=edit_deck).pack(side='right')
    tk.Button(top_row, text='🗑', font=(FONT, 10), bg=th['surface'], fg=th['error'],
              relief='flat', bd=0, cursor='hand2', command=delete_deck).pack(side='right', padx=(0, 6))

    text_col = tk.Frame(top_row, bg=th['surface'])
    text_col.pack(side='left', fill='x', expand=True)
    name_lbl = tk.Label(text_col, text=deck.name, font=(FONT, 13, 'bold'),
                          bg=th['surface'], fg=th['text'], anchor='w')
    name_lbl.pack(fill='x')
    if deck.description:
        desc_lbl = tk.Label(text_col, text=deck.description, font=(FONT, 9),
                              bg=th['surface'], fg=th['text_secondary'], anchor='w')
        desc_lbl.pack(fill='x')

    chip_row = tk.Frame(inner, bg=th['surface'])
    chip_row.pack(fill='x', pady=(10, 6))
    tk.Label(chip_row, text=f"🗂 {count} {t('cards')}", font=(FONT, 9),
              bg=th['surface'], fg=th['text_secondary']).pack(side='left')
    mastered_color = th['success'] if mastered else th['text_secondary']
    tk.Label(chip_row, text=f"{'🏆' if is_complete else '✓'} {mastered} {t('mastered')}",
              font=(FONT, 9), bg=th['surface'], fg=mastered_color).pack(side='right')

    style_name = deck_progress_style(color, th['trough'])
    pb = ttk.Progressbar(inner, style=style_name, orient='horizontal',
                          mode='determinate', maximum=100)
    pb['value'] = progress * 100
    pb.pack(fill='x')

    percent_color = th['success'] if is_complete else th['text_hint']
    tk.Label(inner, text=f"{round(progress * 100)}{t('complete')}", font=(FONT, 8, 'bold' if is_complete else 'normal'),
              bg=th['surface'], fg=percent_color).pack(anchor='w', pady=(6, 0))

    def open_detail(_=None):
        app.show_deck_detail(deck)

    for widget in (card, inner, top_row, icon_lbl, text_col, name_lbl, chip_row):
        widget.bind('<Button-1>', open_detail)
