import tkinter as tk
from tkinter import ttk
from .theme import FONT


class ScrollableFrame(tk.Frame):
    """A vertically scrollable frame. Put your content in `.inner`."""

    def __init__(self, parent, bg, **kwargs):
        super().__init__(parent, bg=bg, **kwargs)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)
        self.inner = tk.Frame(self.canvas, bg=bg)

        self.inner.bind('<Configure>', self._on_inner_configure)
        self._window = self.canvas.create_window((0, 0), window=self.inner, anchor='nw')
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        # The fixed-width scrollbar is packed BEFORE the expandable canvas
        # so it always keeps its reserved space, even when content is wide
        # enough to otherwise starve a widget packed after an expand=True one.
        self.scrollbar.pack(side='right', fill='y')
        self.canvas.pack(side='left', fill='both', expand=True)

        self.canvas.bind('<Configure>', self._on_canvas_configure)
        self.canvas.bind('<Enter>', lambda e: self.canvas.bind_all('<MouseWheel>', self._on_mousewheel))
        self.canvas.bind('<Leave>', lambda e: self.canvas.unbind_all('<MouseWheel>'))

    def _on_inner_configure(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self._window, width=event.width)

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), 'units')


def button(parent, text, command, bg, fg='white', font_size=11, bold=True,
           padx=16, pady=10, active_bg=None, **kwargs):
    """A flat, consistently styled tk.Button."""
    weight = 'bold' if bold else 'normal'
    return tk.Button(
        parent, text=text, command=command,
        bg=bg, fg=fg, activebackground=active_bg or bg, activeforeground=fg,
        font=(FONT, font_size, weight), relief='flat', bd=0, cursor='hand2',
        padx=padx, pady=pady, **kwargs,
    )


class FlipCard(tk.Canvas):
    """A flashcard that visually flips (recto/verso) when its content
    changes via `flip_to()`. Since Tkinter has no real 3D transform, the
    flip is simulated by shrinking the card horizontally to a thin edge,
    swapping the text at the midpoint, then expanding it back out — the
    same illusion classic CSS card-flip animations use, adapted to a
    2D canvas. `set_content()` updates the content instantly (no
    animation), used when switching to a different card.
    """

    def __init__(self, parent, bg_page, surface_color, border_color,
                 text_color, type_color, on_click=None, **kwargs):
        super().__init__(parent, bg=bg_page, highlightthickness=0, bd=0, **kwargs)
        self._surface = surface_color
        self._border = border_color
        self._text_color = text_color
        self._type_color = type_color
        self._type_text = ''
        self._content_text = ''
        self._scale = 1.0        # 1.0 = fully open, 0.0 = edge-on (mid-flip)
        self._animating = False
        self._card_w = max(self.winfo_reqwidth(), 300)
        self._card_h = max(self.winfo_reqheight(), 260)

        self.bind('<Configure>', self._on_resize)
        if on_click:
            self.bind('<Button-1>', lambda e: on_click())
            self.configure(cursor='hand2')

    def _on_resize(self, event):
        if event.width > 1 and event.height > 1:
            self._card_w, self._card_h = event.width, event.height
            self._redraw()

    def set_content(self, type_text: str, content_text: str):
        """Instant update, no animation (e.g. when moving to another card)."""
        self._animating = False
        self._type_text = type_text
        self._content_text = content_text
        self._scale = 1.0
        self._redraw()

    def flip_to(self, type_text: str, content_text: str, on_complete=None, duration_ms=280):
        """Animate the transition to new content: shrink -> swap -> expand."""
        if self._animating:
            return
        self._animating = True
        steps = 16
        half = steps // 2
        interval = max(duration_ms // steps, 10)

        def step(i):
            if i <= half:
                self._scale = 1.0 - (i / half)
            else:
                if i == half + 1:
                    self._type_text = type_text
                    self._content_text = content_text
                self._scale = (i - half) / half
            self._redraw()
            if i < steps:
                self.after(interval, lambda: step(i + 1))
            else:
                self._scale = 1.0
                self._redraw()
                self._animating = False
                if on_complete:
                    on_complete()

        step(0)

    def _redraw(self):
        self.delete('all')
        w, h = self._card_w, self._card_h
        scaled_w = max(int(w * abs(self._scale)), 3)
        x0 = (w - scaled_w) / 2
        x1 = x0 + scaled_w
        radius = 0
        self.create_rectangle(x0, 4, x1, h - 4, fill=self._surface,
                               outline=self._border, width=2)
        # Only draw text once the "card" has opened back up enough — avoids
        # squished/unreadable text mid-flip, which looks more like a real
        # card edge catching the light.
        if abs(self._scale) > 0.35:
            self.create_text(w / 2, 36, text=self._type_text, fill=self._type_color,
                              font=(FONT, 9, 'bold'))
            self.create_text(w / 2, h / 2 + 10, text=self._content_text,
                              fill=self._text_color, font=(FONT, 15),
                              width=max(scaled_w - 44, 60), justify='center')
