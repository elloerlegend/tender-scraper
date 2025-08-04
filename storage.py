import csv
import sqlite3
from typing import List, Dict

def save_to_csv(tenders: List[Dict], filename: str):
    if not tenders:
        print("Нет данных для сохранения.")
        return
    keys = tenders[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(tenders)

def save_to_sqlite(tenders: List[Dict], db_path: str = "tenders.db"):
    if not tenders:
        print("Нет данных для сохранения.")
        return
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS tenders (
            number TEXT PRIMARY KEY,
            link TEXT,
            buyer TEXT,
            title TEXT,
            deadline TEXT
        )
    """)
    for t in tenders:
        cur.execute("""
            INSERT OR REPLACE INTO tenders (number, link, buyer, title, deadline)
            VALUES (:number, :link, :buyer, :title, :deadline)
        """, t)
    conn.commit()
    conn.close()
