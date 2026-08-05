import sqlite3
import datetime
import shutil
from pathlib import Path
from dataclasses import dataclass
from typing import Optional, List

from . import security

APP_DIR = Path.home() / ".flashcard_app"
APP_DIR.mkdir(exist_ok=True)
DB_PATH = APP_DIR / "flashcard_app.db"


@dataclass
class Deck:
    id: Optional[int]
    name: str
    description: str
    icon: str
    color: str
    created_at: str
    updated_at: str


@dataclass
class Flashcard:
    id: Optional[int]
    deck_id: int
    question: str
    answer: str
    is_mastered: bool
    study_count: int
    created_at: str


class Database:
    def __init__(self, path=DB_PATH):
        self.path = Path(path)
        self.conn = self._connect_safely(self.path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute('PRAGMA foreign_keys = ON')
        self._create_tables()

    @staticmethod
    def _connect_safely(path: Path) -> sqlite3.Connection:
        """Open the database, quarantining and recreating it if the file
        turns out to be corrupted instead of crashing the whole app."""
        try:
            conn = sqlite3.connect(str(path))
            conn.execute('PRAGMA integrity_check')
            return conn
        except sqlite3.DatabaseError:
            try:
                if path.exists():
                    backup = path.with_suffix('.corrupt.bak')
                    shutil.move(str(path), str(backup))
            except OSError:
                pass
            return sqlite3.connect(str(path))

    def _create_tables(self):
        cur = self.conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS decks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            icon TEXT NOT NULL DEFAULT '📚',
            color TEXT NOT NULL DEFAULT '#6366F1',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )''')
        cur.execute('''CREATE TABLE IF NOT EXISTS flashcards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            deck_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            is_mastered INTEGER NOT NULL DEFAULT 0,
            study_count INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            FOREIGN KEY(deck_id) REFERENCES decks(id)
        )''')
        self.conn.commit()

    # ===== Deck CRUD =====
    def insert_deck(self, name, description, icon, color) -> int:
        name = security.sanitize_deck_name(name)
        description = security.sanitize_deck_description(description)
        color = security.sanitize_color(color)
        now = datetime.datetime.now().isoformat()
        cur = self.conn.cursor()
        cur.execute(
            'INSERT INTO decks (name, description, icon, color, created_at, updated_at) '
            'VALUES (?,?,?,?,?,?)',
            (name, description, icon, color, now, now),
        )
        self.conn.commit()
        return cur.lastrowid

    def update_deck(self, deck_id, name, description, icon, color):
        name = security.sanitize_deck_name(name)
        description = security.sanitize_deck_description(description)
        color = security.sanitize_color(color)
        now = datetime.datetime.now().isoformat()
        cur = self.conn.cursor()
        cur.execute(
            'UPDATE decks SET name=?, description=?, icon=?, color=?, updated_at=? WHERE id=?',
            (name, description, icon, color, now, deck_id),
        )
        self.conn.commit()

    def delete_deck(self, deck_id):
        cur = self.conn.cursor()
        cur.execute('DELETE FROM flashcards WHERE deck_id=?', (deck_id,))
        cur.execute('DELETE FROM decks WHERE id=?', (deck_id,))
        self.conn.commit()

    def get_all_decks(self) -> List[Deck]:
        cur = self.conn.cursor()
        cur.execute('SELECT * FROM decks ORDER BY created_at DESC')
        return [self._row_to_deck(r) for r in cur.fetchall()]

    def get_deck(self, deck_id) -> Optional[Deck]:
        cur = self.conn.cursor()
        cur.execute('SELECT * FROM decks WHERE id=?', (deck_id,))
        row = cur.fetchone()
        return self._row_to_deck(row) if row else None

    def _row_to_deck(self, row) -> Deck:
        return Deck(
            id=row['id'], name=row['name'], description=row['description'] or '',
            icon=row['icon'], color=row['color'],
            created_at=row['created_at'], updated_at=row['updated_at'],
        )

    # ===== Flashcard CRUD =====
    def insert_flashcard(self, deck_id, question, answer):
        question = security.sanitize_card_text(question)
        answer = security.sanitize_card_text(answer)
        now = datetime.datetime.now().isoformat()
        cur = self.conn.cursor()
        cur.execute(
            'INSERT INTO flashcards (deck_id, question, answer, is_mastered, study_count, created_at) '
            'VALUES (?,?,?,0,0,?)',
            (deck_id, question, answer, now),
        )
        self.conn.commit()
        return cur.lastrowid

    def update_flashcard(self, card_id, question=None, answer=None, is_mastered=None):
        card = self.get_flashcard(card_id)
        if not card:
            return
        q = security.sanitize_card_text(question) if question is not None else card.question
        a = security.sanitize_card_text(answer) if answer is not None else card.answer
        m = is_mastered if is_mastered is not None else card.is_mastered
        cur = self.conn.cursor()
        cur.execute(
            'UPDATE flashcards SET question=?, answer=?, is_mastered=? WHERE id=?',
            (q, a, 1 if m else 0, card_id),
        )
        self.conn.commit()

    def delete_flashcard(self, card_id):
        cur = self.conn.cursor()
        cur.execute('DELETE FROM flashcards WHERE id=?', (card_id,))
        self.conn.commit()

    def get_flashcard(self, card_id) -> Optional[Flashcard]:
        cur = self.conn.cursor()
        cur.execute('SELECT * FROM flashcards WHERE id=?', (card_id,))
        row = cur.fetchone()
        return self._row_to_card(row) if row else None

    def get_flashcards_by_deck(self, deck_id) -> List[Flashcard]:
        cur = self.conn.cursor()
        cur.execute('SELECT * FROM flashcards WHERE deck_id=? ORDER BY id', (deck_id,))
        return [self._row_to_card(r) for r in cur.fetchall()]

    def _row_to_card(self, row) -> Flashcard:
        return Flashcard(
            id=row['id'], deck_id=row['deck_id'], question=row['question'], answer=row['answer'],
            is_mastered=bool(row['is_mastered']), study_count=row['study_count'],
            created_at=row['created_at'],
        )

    # ===== Stats =====
    def get_card_count(self, deck_id) -> int:
        cur = self.conn.cursor()
        cur.execute('SELECT COUNT(*) FROM flashcards WHERE deck_id=?', (deck_id,))
        return cur.fetchone()[0]

    def get_mastered_count(self, deck_id) -> int:
        cur = self.conn.cursor()
        cur.execute('SELECT COUNT(*) FROM flashcards WHERE deck_id=? AND is_mastered=1', (deck_id,))
        return cur.fetchone()[0]

    def get_total_card_count(self) -> int:
        cur = self.conn.cursor()
        cur.execute('SELECT COUNT(*) FROM flashcards')
        return cur.fetchone()[0]

    def get_total_mastered_count(self) -> int:
        cur = self.conn.cursor()
        cur.execute('SELECT COUNT(*) FROM flashcards WHERE is_mastered=1')
        return cur.fetchone()[0]

    def wipe_all_data(self):
        cur = self.conn.cursor()
        cur.execute('DELETE FROM flashcards')
        cur.execute('DELETE FROM decks')
        self.conn.commit()

    def close(self):
        self.conn.close()
