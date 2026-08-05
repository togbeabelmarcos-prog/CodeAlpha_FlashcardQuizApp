import random
import tkinter as tk
from tkinter import ttk, messagebox

from .. import settings
from ..strings import t
from ..theme import FONT, deck_progress_style
from ..widgets import button, FlipCard


def build(app, deck):
    th = app.theme()
    root = app.container
    root.configure(bg=th['bg'])
    color = deck.color

    all_cards = app.db.get_flashcards_by_deck(deck.id)
    if all_cards:
        settings.record_study_activity()

    state = {
        'displayed': list(all_cards),
        'index': 0,
        'flipped': False,
        'only_unmastered': False,
    }

    # ============================================================
    # Everything below is built ONCE. Navigating between cards,
    # flipping, shuffling, filtering etc. only *updates* these
    # existing widgets (text/content) instead of destroying and
    # rebuilding them — this is what lets the flip actually animate,
    # and it also sidesteps the pack-ordering pitfalls entirely.
    # ============================================================

    # ---- Header ----
    header = tk.Frame(root, bg=th['bg'])
    header.pack(fill='x', padx=20, pady=(20, 4))
    tk.Button(header, text='←', font=(FONT, 14), bg=th['bg'], fg=th['text'],
              relief='flat', bd=0, cursor='hand2', command=app.show_home).pack(side='left')

    shuffle_btn = tk.Button(header, text='🔀', font=(FONT, 13), bg=th['bg'], fg=th['text'],
                             relief='flat', bd=0, cursor='hand2',
                             command=lambda: do_shuffle())
    shuffle_btn.pack(side='right')

    tk.Label(header, text=f"{deck.icon}  {deck.name}", font=(FONT, 15, 'bold'),
              bg=th['bg'], fg=th['text'], wraplength=200, justify='left').pack(
        side='left', padx=10, fill='x', expand=True)

    if not all_cards:
        empty = tk.Frame(root, bg=th['bg'])
        empty.pack(fill='both', expand=True)
        tk.Label(empty, text='🗂', font=(FONT, 44), bg=th['bg']).pack(pady=(60, 12))
        tk.Label(empty, text=t('noFlashcards'), font=(FONT, 14, 'bold'),
                  bg=th['bg'], fg=th['text']).pack()
        tk.Label(empty, text=t('noFlashcardsDesc'), font=(FONT, 10),
                  bg=th['bg'], fg=th['text_secondary']).pack(pady=(4, 20))
        button(empty, f"＋  {t('addFirstCard')}",
               lambda: app.show_card_form(deck.id, on_done=lambda: app.show_deck_detail(deck)),
               bg=color).pack()
        return

    # ---- Filter row ----
    filter_row = tk.Frame(root, bg=th['bg'])
    filter_row.pack(fill='x', padx=20, pady=(8, 4))
    filter_var = tk.BooleanVar(value=False)
    tk.Checkbutton(filter_row, variable=filter_var, command=lambda: toggle_filter(),
                   bg=th['bg'], activebackground=th['bg'], selectcolor=th['surface'],
                   fg=th['text']).pack(side='right')
    tk.Label(filter_row, text=t('onlyUnmastered'), font=(FONT, 10),
              bg=th['bg'], fg=th['text']).pack(side='left')

    # ---- Progress info ----
    progress_wrap = tk.Frame(root, bg=th['bg'])
    progress_wrap.pack(fill='x', padx=20, pady=(4, 8))
    progress_label = tk.Label(progress_wrap, font=(FONT, 9), bg=th['bg'], fg=th['text_secondary'])
    progress_label.pack(anchor='w')
    style_name = deck_progress_style(color, th['trough'])
    progress_bar = ttk.Progressbar(progress_wrap, style=style_name, orient='horizontal',
                                    mode='determinate', maximum=100)
    progress_bar.pack(fill='x', pady=(4, 0))

    # ---- Action row (packed FIRST, pinned to the bottom, so its buttons
    # are always visible no matter the window size) ----
    action_row = tk.Frame(root, bg=th['bg'])
    action_row.pack(side='bottom', fill='x', padx=20, pady=(0, 20))

    nav_row = tk.Frame(action_row, bg=th['bg'])
    nav_row.pack(fill='x', pady=(4, 8))
    prev_btn = button(nav_row, f"←  {t('previous')}", lambda: go_prev(), bg=th['text_secondary'])
    prev_btn.pack(side='left', expand=True, fill='x', padx=(0, 4))
    next_btn = button(nav_row, f"{t('next')}  →", lambda: go_next(), bg=color)
    next_btn.pack(side='right', expand=True, fill='x', padx=(4, 0))

    mastered_btn = button(action_row, t('markAsMastered'), lambda: toggle_mastered(),
                           bg=th['border'], fg=th['text'])
    mastered_btn.pack(fill='x', pady=(0, 8))

    edit_del_row = tk.Frame(action_row, bg=th['bg'])
    edit_del_row.pack(fill='x', pady=(0, 8))
    edit_btn = button(edit_del_row, f"✎  {t('edit')}", lambda: open_edit(),
                       bg=th['border'], fg=th['text'])
    edit_btn.pack(side='left', expand=True, fill='x', padx=(0, 4))
    delete_btn = button(edit_del_row, f"🗑  {t('delete')}", lambda: confirm_delete_current(),
                         bg=th['error'])
    delete_btn.pack(side='left', expand=True, fill='x', padx=(4, 0))

    button(action_row, f"＋  {t('addNewCard')}",
           lambda: app.show_card_form(deck.id, on_done=lambda: app.show_deck_detail(deck)),
           bg=th['border'], fg=th['text']).pack(fill='x')

    # ---- Card area (fills whatever space remains above the buttons) ----
    card_area = tk.Frame(root, bg=th['bg'])
    card_area.pack(fill='both', expand=True, padx=20, pady=8)

    # The button is packed FIRST, pinned to the bottom of card_area, so it
    # always keeps its reserved space — the flip card (which expands to
    # fill whatever remains) is packed afterward.
    show_answer_btn = button(card_area, t('showAnswerBtn'), lambda: do_flip(),
                              bg=color, font_size=10)
    show_answer_btn.pack(side='bottom', pady=(10, 0))

    flip_card = FlipCard(card_area, bg_page=th['bg'], surface_color=th['surface'],
                          border_color=color, text_color=th['text'], type_color=color,
                          on_click=lambda: do_flip())
    flip_card.pack(fill='both', expand=True)

    # ---- Logic ----

    def current_card():
        d = state['displayed']
        return d[state['index']] if d else None

    def update_display(animate=False):
        displayed = state['displayed']
        empty = not displayed

        toggle_state = 'disabled' if empty else 'normal'
        for b in (show_answer_btn, prev_btn, next_btn, mastered_btn, edit_btn, delete_btn):
            b.configure(state=toggle_state)

        if empty:
            progress_label.configure(text='')
            progress_bar['value'] = 100
            flip_card.set_content('🏆', t('deckCompleted'))
            show_answer_btn.configure(text=t('showAnswerBtn'))
            mastered_btn.configure(text=t('markAsMastered'), bg=th['border'], fg=th['text'])
            return

        idx = state['index']
        card = displayed[idx]
        progress_label.configure(text=f"{t('cardOf')} {idx + 1} {t('of')} {len(displayed)}")
        progress_bar['value'] = ((idx + 1) / len(displayed)) * 100

        type_text = t('answer') if state['flipped'] else t('question')
        content_text = card.answer if state['flipped'] else card.question

        def after_flip():
            show_answer_btn.configure(
                text=t('showQuestionBtn') if state['flipped'] else t('showAnswerBtn'))

        if animate:
            flip_card.flip_to(type_text, content_text, on_complete=after_flip)
        else:
            flip_card.set_content(type_text, content_text)
            after_flip()

        mastered_text = ('✓  ' + t('removeFromMastered')) if card.is_mastered else (
            '☐  ' + t('markAsMastered'))
        mastered_bg = th['success'] if card.is_mastered else th['border']
        mastered_fg = 'white' if card.is_mastered else th['text']
        mastered_btn.configure(text=mastered_text, bg=mastered_bg, fg=mastered_fg,
                                activebackground=mastered_bg)

    def apply_filter(reset_index=True):
        if state['only_unmastered']:
            state['displayed'] = [c for c in all_cards if not c.is_mastered]
        else:
            state['displayed'] = list(all_cards)
        if reset_index or state['index'] >= len(state['displayed']):
            state['index'] = 0
        state['flipped'] = False
        update_display(animate=False)

    def toggle_filter():
        state['only_unmastered'] = filter_var.get()
        apply_filter()

    def do_flip():
        if not state['displayed']:
            return
        state['flipped'] = not state['flipped']
        update_display(animate=True)

    def go_next():
        if state['index'] < len(state['displayed']) - 1:
            state['index'] += 1
            state['flipped'] = False
            update_display(animate=False)
        else:
            app.flash(t('reachedEnd'))

    def go_prev():
        if state['index'] > 0:
            state['index'] -= 1
            state['flipped'] = False
            update_display(animate=False)
        else:
            app.flash(t('alreadyAtStart'))

    def do_shuffle():
        if len(state['displayed']) < 2:
            return
        random.shuffle(state['displayed'])
        state['index'] = 0
        state['flipped'] = False
        update_display(animate=False)
        app.flash(t('shuffled'))

    def toggle_mastered():
        card = current_card()
        if card is None:
            return
        new_val = not card.is_mastered
        app.db.update_flashcard(card.id, is_mastered=new_val)
        card.is_mastered = new_val
        app.flash(t('cardMarked') if new_val else t('cardRemoved'))
        if new_val and all(c.is_mastered for c in all_cards):
            show_celebration()
        elif state['only_unmastered'] and new_val:
            apply_filter(reset_index=False)
        else:
            update_display(animate=False)

    def open_edit():
        card = current_card()
        if card is None:
            return
        app.show_card_form(deck.id, card, on_done=lambda: app.show_deck_detail(deck))

    def confirm_delete_current():
        card = current_card()
        if card is None:
            return
        if messagebox.askyesno(t('deleteCard'), t('deleteCardDesc')):
            app.db.delete_flashcard(card.id)
            all_cards.remove(card)
            apply_filter(reset_index=False)
            app.flash(t('cardDeleted'))

    def show_celebration():
        win = tk.Toplevel(app)
        win.title('')
        win.configure(bg=th['surface'])
        win.geometry('320x380')
        win.resizable(False, False)
        win.transient(app)
        win.grab_set()

        tk.Label(win, text='🏆', font=(FONT, 48), bg=th['surface']).pack(pady=(28, 6))
        tk.Label(win, text=t('congratulations'), font=(FONT, 16, 'bold'),
                  bg=th['surface'], fg=th['text']).pack()
        tk.Label(win, text=t('deckCompleted'), font=(FONT, 12, 'bold'),
                  bg=th['surface'], fg=th['success']).pack(pady=(6, 8))
        tk.Label(win, text=t('deckCompletedDesc'), font=(FONT, 10), wraplength=260,
                  justify='center', bg=th['surface'], fg=th['text_secondary']).pack(padx=20)

        def study_again():
            win.destroy()
            filter_var.set(False)
            state['only_unmastered'] = False
            apply_filter()

        def back_to_decks():
            win.destroy()
            app.show_home()

        button(win, t('studyAgain'), study_again, bg=color).pack(fill='x', padx=24, pady=(20, 8))
        button(win, t('backToDecks'), back_to_decks, bg=th['border'], fg=th['text']).pack(
            fill='x', padx=24)

    apply_filter()
