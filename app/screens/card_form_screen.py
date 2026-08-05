import tkinter as tk
from .. import security
from ..strings import t
from ..theme import FONT
from ..widgets import ScrollableFrame, button


def build(app, deck_id, card=None, on_done=None):
    th = app.theme()
    root = app.container
    root.configure(bg=th['bg'])
    is_editing = card is not None

    back = on_done if on_done else app.show_home

    header = tk.Frame(root, bg=th['bg'])
    header.pack(fill='x', padx=20, pady=(20, 8))
    tk.Button(header, text='←', font=(FONT, 14), bg=th['bg'], fg=th['text'],
              relief='flat', bd=0, cursor='hand2', command=back).pack(side='left')
    tk.Label(header, text=t('editFlashcard') if is_editing else t('createFlashcard'),
              font=(FONT, 16, 'bold'), bg=th['bg'], fg=th['text']).pack(side='left', padx=10)

    # ---- Cancel / Save: pinned to the bottom, always visible ----
    btn_row = tk.Frame(root, bg=th['bg'])
    btn_row.pack(side='bottom', fill='x', padx=20, pady=(8, 20))

    # ---- Scrollable form body ----
    scroll = ScrollableFrame(root, bg=th['bg'])
    scroll.pack(fill='both', expand=True, padx=20)
    body = scroll.inner

    tk.Label(body, text=t('questionLabel'), font=(FONT, 10, 'bold'),
              bg=th['bg'], fg=th['text_secondary']).pack(anchor='w')
    question_text = tk.Text(body, font=(FONT, 12), bg=th['surface'], fg=th['text'],
                             relief='flat', height=5, insertbackground=th['text'], wrap='word')
    question_text.pack(fill='x', pady=(4, 16))
    if is_editing:
        question_text.insert('1.0', card.question)

    tk.Label(body, text=t('answerLabel'), font=(FONT, 10, 'bold'),
              bg=th['bg'], fg=th['text_secondary']).pack(anchor='w')
    answer_text = tk.Text(body, font=(FONT, 12), bg=th['surface'], fg=th['text'],
                           relief='flat', height=5, insertbackground=th['text'], wrap='word')
    answer_text.pack(fill='x', pady=(4, 16))
    if is_editing:
        answer_text.insert('1.0', card.answer)

    def save():
        question = security.sanitize_card_text(question_text.get('1.0', 'end-1c'))
        answer = security.sanitize_card_text(answer_text.get('1.0', 'end-1c'))
        if not question or not answer:
            app.flash(t('fillAllFields'))
            return
        if is_editing:
            app.db.update_flashcard(card.id, question=question, answer=answer)
            app.flash(t('flashcardUpdated'))
        else:
            app.db.insert_flashcard(deck_id, question, answer)
            app.flash(t('flashcardCreated'))
        back()

    button(btn_row, t('cancel'), back, bg=th['border'], fg=th['text']).pack(
        side='left', expand=True, fill='x', padx=(0, 6))
    button(btn_row, t('update') if is_editing else t('create'), save, bg=th['primary']).pack(
        side='right', expand=True, fill='x', padx=(6, 0))
