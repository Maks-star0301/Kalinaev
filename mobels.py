from database import get_db

class User:
    @staticmethod
    def get_all():
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM users ORDER BY created_at DESC')
        return cursor.fetchall()

    @staticmethod
    def get_by_id(user_id):
        db = get_db()
        cursor = db.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        return cursor.fetchone()

    @staticmethod
    def create(name, email, age):
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            'INSERT INTO users (name, email, age) VALUES (?, ?, ?)',
            (name, email, age)
        )
        db.commit()
        return cursor.lastrowid

    @staticmethod
    def update(user_id, name, email, age):
        db = get_db()
        cursor = db.cursor()
        cursor.execute(
            'UPDATE users SET name = ?, email = ?, age = ? WHERE id = ?',
            (name, email, age, user_id)
        )
        db.commit()
        return cursor.rowcount > 0

    @staticmethod
    def delete(user_id):
        db = get_db()
        cursor = db.cursor()
        cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
        db.commit()
        return cursor.rowcount > 0