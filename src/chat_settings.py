import sqlite3
from pathlib import Path
from typing import Literal

SpamMode = Literal["off", "silent", "ban"]


class ChatSettings:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self._db = sqlite3.connect(path)
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS chat_settings ("
            "chat_id INTEGER PRIMARY KEY, spam_mode TEXT NOT NULL CHECK (spam_mode IN ('silent','ban')))"
        )
        self._db.commit()
        self._modes: dict[int, SpamMode] = {
            chat_id: mode for chat_id, mode in self._db.execute("SELECT chat_id, spam_mode FROM chat_settings")
        }

    def get_spam_mode(self, chat_id: int) -> SpamMode:
        return self._modes.get(chat_id, "off")

    def set_spam_mode(self, chat_id: int, mode: SpamMode) -> None:
        if mode == "off":
            self._db.execute("DELETE FROM chat_settings WHERE chat_id = ?", (chat_id,))
            self._modes.pop(chat_id, None)
        else:
            self._db.execute(
                "INSERT INTO chat_settings (chat_id, spam_mode) VALUES (?, ?) "
                "ON CONFLICT(chat_id) DO UPDATE SET spam_mode = excluded.spam_mode",
                (chat_id, mode),
            )
            self._modes[chat_id] = mode
        self._db.commit()
