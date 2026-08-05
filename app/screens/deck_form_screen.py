import tkinter as tk
from .. import security
from ..strings import t
from ..theme import FONT, DECK_ICONS, DECK_COLORS
from ..widgets import ScrollableFrame, button


def build(app, deck=None):
    th = app.theme()
    root = app.container
    root.configure(bg=th['bg'])
    is_editing = deck is not None

    header = tk.Frame(root, bg=th['bg'])
    header.pack(fill='x', padx=20, pady=(20, 8))
    tk.Button(header, text='←', font=(FONT, 14), bg=th['bg'], fg=th['text'],
              relief='flat', bd=0, cursor='hand2', command=app.show_home).pack(side='left')
    tk.Label(header, text=t('editDeck') if is_editing else t('createDeck'),
              font=(FONT, 16, 'bold'), bg=th['bg'], fg=th['text']).pack(side='left', padx=10)

    # ---- Cancel / Save buttons: packed FIRST and pinned to the bottom so
    # they are always visible, regardless of how much content is above
    # (icon grid, color grid, etc.) or how small the window is. ----
    btn_row = tk.Frame(root, bg=th['bg'])
    btn_row.pack(side='bottom', fill='x', padx=20, pady=(8, 20))

    # ---- Scrollable form body (fills the remaining space) ----
    scroll = ScrollableFrame(root, bg=th['bg'])
    scroll.pack(fill='both', expand=True, padx=20)
    body = scroll.inner

    selected_icon = tk.StringVar(value=deck.icon if is_editing else DECK_ICONS[0])
    selected_color = tk.StringVar(value=deck.color if is_editing else DECK_COLORS[0])

    # ---- Preview ----
    preview_wrap = tk.Frame(body, bg=th['bg'])
    preview_wrap.pack(pady=(10, 20))
    preview = tk.Label(preview_wrap, font=(FONT, 30), width=3, height=1)
    preview.pack()

    def refresh_preview():
        preview.configure(text=selected_icon.get(), bg=selected_color.get(), fg='white')

    refresh_preview()

    # ---- Name ----
    tk.Label(body, text=t('deckName'), font=(FONT, 10, 'bold'),
              bg=th['bg'], fg=th['text_secondary']).pack(anchor='w')
    validate_name = (body.register(
        lambda new_text: len(new_text) <= security.MAX_DECK_NAME_LEN), '%P')
    name_entry = tk.Entry(body, font=(FONT, 12), bg=th['surface'], fg=th['text'],
                           relief='flat', insertbackground=th['text'],
                           validate='key', validatecommand=validate_name)
    name_entry.pack(fill='x', ipady=8, pady=(4, 16))
    if is_editing:
        name_entry.insert(0, deck.name)

    # ---- Description ----
    tk.Label(body, text=t('description'), font=(FONT, 10, 'bold'),
              bg=th['bg'], fg=th['text_secondary']).pack(anchor='w')
    desc_text = tk.Text(body, font=(FONT, 11), bg=th['surface'], fg=th['text'],
                         relief='flat', height=3, insertbackground=th['text'], wrap='word')
    desc_text.pack(fill='x', pady=(4, 20))
    if is_editing and deck.description:
        desc_text.insert('1.0', deck.description)

    # ---- Icon picker ----
    tk.Label(body, text=t('chooseIcon'), font=(FONT, 11, 'bold'),
              bg=th['bg'], fg=th['text']).pack(anchor='w', pady=(0, 8))
    icon_grid = tk.Frame(body, bg=th['bg'])
    icon_grid.pack(fill='x', pady=(0, 20))

    icon_buttons = {}

    def pick_icon(icon):
        selected_icon.set(icon)
        for i, b in icon_buttons.items():
            b.configure(highlightbackground=selected_color.get() if i == icon else th['bg'],
                        highlightthickness=2 if i == icon else 0)
        refresh_preview()

    cols = 5
    for idx, icon in enumerate(DECK_ICONS):
        b = tk.Button(icon_grid, text=icon, font=(FONT, 14), bg=th['surface'],
                       relief='flat', bd=0, width=2, height=1, cursor='hand2',
                       command=lambda i=icon: pick_icon(i))
        b.grid(row=idx // cols, column=idx % cols, padx=3, pady=3)
        icon_buttons[icon] = b
    pick_icon(selected_icon.get())

    # ---- Color picker ----
    tk.Label(body, text=t('chooseColor'), font=(FONT, 11, 'bold'),
              bg=th['bg'], fg=th['text']).pack(anchor='w', pady=(0, 8))
    color_grid = tk.Frame(body, bg=th['bg'])
    color_grid.pack(fill='x', pady=(0, 24))

    color_buttons = {}

    def pick_color(color):
        selected_color.set(color)
        for c, b in color_buttons.items():
            b.configure(text='✓' if c == color else '', highlightthickness=3 if c == color else 0,
                        highlightbackground='white' if th['bg'] == '#121317' else '#333')
        for i, b in icon_buttons.items():
            if i == selected_icon.get():
                b.configure(highlightbackground=color)
        refresh_preview()

    for idx, color in enumerate(DECK_COLORS):
        b = tk.Button(color_grid, text='', font=(FONT, 10, 'bold'), bg=color, fg='white',
                       relief='flat', bd=0, width=3, height=1, cursor='hand2',
                       activebackground=color, command=lambda c=color: pick_color(c))
        b.grid(row=idx // 5, column=idx % 5, padx=4, pady=4)
        color_buttons[color] = b
    pick_color(selected_color.get())

    # ---- Buttons (row already created & pinned to bottom above) ----
    def save():
        name = security.sanitize_deck_name(name_entry.get())
        if not name:
            app.flash(t('enterDeckName'))
            return
        description = security.sanitize_deck_description(desc_text.get('1.0', 'end-1c'))
        if is_editing:
            app.db.update_deck(deck.id, name, description, selected_icon.get(), selected_color.get())
            app.show_home()
            app.flash(t('deckUpdated'))
        else:
            app.db.insert_deck(name, description, selected_icon.get(), selected_color.get())
            app.show_home()
            app.flash(t('deckCreated'))

    button(btn_row, t('cancel'), app.show_home, bg=th['border'], fg=th['text']).pack(
        side='left', expand=True, fill='x', padx=(0, 6))
    button(btn_row, t('update') if is_editing else t('create'), save, bg=th['primary']).pack(
        side='right', expand=True, fill='x', padx=(6, 0))
