import json
from pathlib import Path
from datetime import date, timedelta

APP_DIR = Path.home() / ".flashcard_app"
APP_DIR.mkdir(exist_ok=True)
SETTINGS_PATH = APP_DIR / "settings.json"

DEFAULTS = {
    "language": None,
    "dark_mode": False,
    "last_study_date": None,
    "streak": 0,
}


def _load():
    if SETTINGS_PATH.exists():
        try:
            with open(SETTINGS_PATH, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if not isinstance(data, dict):
                return DEFAULTS.copy()
            merged = DEFAULTS.copy()
            merged.update(data)
            return _validate(merged)
        except (json.JSONDecodeError, OSError, UnicodeDecodeError):
            return DEFAULTS.copy()
    return DEFAULTS.copy()


def _validate(d: dict) -> dict:
    """Defensive type-checking in case settings.json was hand-edited or
    corrupted: fall back to safe defaults for any malformed field instead
    of letting a bad value crash the UI."""
    if d.get('language') not in ('en', 'fr', None):
        d['language'] = None
    if not isinstance(d.get('dark_mode'), bool):
        d['dark_mode'] = False
    if d.get('last_study_date') is not None and not isinstance(d.get('last_study_date'), str):
        d['last_study_date'] = None
    if not isinstance(d.get('streak'), int) or d.get('streak', 0) < 0:
        d['streak'] = 0
    return d


def _save(data):
    try:
        with open(SETTINGS_PATH, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
    except OSError:
        pass  # Non-fatal: preferences just won't persist this time.


def get_language():
    return _load().get('language')


def set_language(code):
    d = _load()
    d['language'] = code
    _save(d)


def get_dark_mode():
    return _load().get('dark_mode', False)


def set_dark_mode(value):
    d = _load()
    d['dark_mode'] = value
    _save(d)


def record_study_activity():
    d = _load()
    today = date.today().isoformat()
    last = d.get('last_study_date')
    streak = d.get('streak', 0)
    if last == today:
        return streak
    if last:
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        streak = streak + 1 if last == yesterday else 1
    else:
        streak = 1
    d['last_study_date'] = today
    d['streak'] = streak
    _save(d)
    return streak


def get_streak():
    d = _load()
    last = d.get('last_study_date')
    if not last:
        return 0
    today = date.today().isoformat()
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    if last not in (today, yesterday):
        return 0
    return d.get('streak', 0)


def reset_streak():
    d = _load()
    d['last_study_date'] = None
    d['streak'] = 0
    _save(d)
