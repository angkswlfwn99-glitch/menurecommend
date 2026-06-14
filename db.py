import sqlite3
import json
import os
import time

DB_PATH = os.environ.get('DB_PATH', 'jummecchu.db')


def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_conn() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS rooms (
                id TEXT PRIMARY KEY,
                host_name TEXT NOT NULL,
                created_at REAL NOT NULL,
                status TEXT NOT NULL DEFAULT 'waiting',
                users TEXT NOT NULL DEFAULT '{}',
                recommendations TEXT NOT NULL DEFAULT '[]'
            )
        ''')
        conn.commit()


def create_room(room_id, host_name):
    with get_conn() as conn:
        conn.execute(
            'INSERT INTO rooms (id, host_name, created_at, status, users, recommendations) VALUES (?, ?, ?, ?, ?, ?)',
            (room_id, host_name, time.time(), 'waiting', '{}', '[]')
        )
        conn.commit()


def get_room(room_id):
    with get_conn() as conn:
        row = conn.execute('SELECT * FROM rooms WHERE id = ?', (room_id,)).fetchone()
        if not row:
            return None
        return {
            'id': row['id'],
            'host_name': row['host_name'],
            'created_at': row['created_at'],
            'status': row['status'],
            'users': json.loads(row['users']),
            'recommendations': json.loads(row['recommendations']),
        }


def update_room(room_id, **fields):
    """status, users, recommendations 중 변경할 필드만 넘기면 됨"""
    room = get_room(room_id)
    if not room:
        return None
    for k, v in fields.items():
        room[k] = v
    with get_conn() as conn:
        conn.execute(
            'UPDATE rooms SET status=?, users=?, recommendations=? WHERE id=?',
            (room['status'], json.dumps(room['users'], ensure_ascii=False),
             json.dumps(room['recommendations'], ensure_ascii=False), room_id)
        )
        conn.commit()
    return room


def cleanup_old_rooms():
    cutoff = time.time() - 86400  # 24시간
    with get_conn() as conn:
        conn.execute('DELETE FROM rooms WHERE created_at < ?', (cutoff,))
        conn.commit()


init_db()
