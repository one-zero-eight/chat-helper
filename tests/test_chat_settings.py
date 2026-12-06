import sqlite3

from src.chat_settings import ChatSettings


def test_spam_mode_persistence_and_isolation(tmp_path):
    path = tmp_path / "s.sqlite3"
    s = ChatSettings(path)
    assert s.get_spam_mode(1) == "off"
    s.set_spam_mode(1, "ban")
    s.set_spam_mode(2, "silent")
    assert s.get_spam_mode(1) == "ban"
    assert s.get_spam_mode(2) == "silent"
    assert ChatSettings(path).get_spam_mode(1) == "ban"
    s.set_spam_mode(1, "off")
    assert s.get_spam_mode(1) == "off"
    assert s.get_spam_mode(2) == "silent"
    rows = sqlite3.connect(path).execute("SELECT chat_id FROM chat_settings").fetchall()
    assert rows == [(2,)]
