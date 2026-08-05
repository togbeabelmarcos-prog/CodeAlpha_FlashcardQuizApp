from tkinter import ttk

FONT = "Segoe UI"

LIGHT = {
    'bg': '#F7F8FC',
    'surface': '#FFFFFF',
    'text': '#1F2937',
    'text_secondary': '#6B7280',
    'text_hint': '#9CA3AF',
    'border': '#E5E7EB',
    'primary': '#6366F1',
    'primary_dark': '#4F46E5',
    'success': '#10B981',
    'error': '#EF4444',
    'accent': '#F59E0B',
    'trough': '#E5E7EB',
}

DARK = {
    'bg': '#121317',
    'surface': '#1E2029',
    'text': '#F3F4F6',
    'text_secondary': '#B0B4C0',
    'text_hint': '#7A7F8C',
    'border': '#2A2D37',
    'primary': '#6366F1',
    'primary_dark': '#818CF8',
    'success': '#10B981',
    'error': '#EF4444',
    'accent': '#F59E0B',
    'trough': '#2A2D37',
}

DECK_COLORS = [
    '#6366F1', '#EC4899', '#F59E0B', '#10B981', '#3B82F6',
    '#EF4444', '#8B5CF6', '#14B8A6', '#F97316', '#06B6D4',
]

DECK_ICONS = [
    '📚', '🧠', '🌍', '🔬', '➗', '🎨', '🎵', '💻',
    '⚗', '🏛', '⚽', '🍳', '✈', '💰', '🩺', '⚖',
    '🌱', '🎬', '📖', '🗣',
]


def get_theme(dark_mode: bool):
    return DARK if dark_mode else LIGHT


_progress_style_cache = set()


def deck_progress_style(color_hex: str, trough: str) -> str:
    """Create (once) and return a ttk Progressbar style name for a given color."""
    style_name = f"Deck{color_hex.replace('#', '')}.Horizontal.TProgressbar"
    key = (style_name, trough)
    if key not in _progress_style_cache:
        style = ttk.Style()
        style.configure(style_name, troughcolor=trough, background=color_hex,
                         bordercolor=trough, lightcolor=color_hex, darkcolor=color_hex)
        _progress_style_cache.add(key)
    return style_name
