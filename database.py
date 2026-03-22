import aiosqlite
from config import DB_NAME


async def create_table():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS quiz_state (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                question_index INTEGER,
                score INTEGER DEFAULT 0
            )
        ''')
        await db.commit()


async def get_quiz_index(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute(
            'SELECT question_index FROM quiz_state WHERE user_id = ?',
            (user_id,)
        ) as cursor:
            result = await cursor.fetchone()
            return result[0] if result else 0


async def update_quiz_index(user_id, index, username=None):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            '''
            INSERT OR REPLACE INTO quiz_state 
            (user_id, username, question_index, score)
            VALUES (?, ?, ?, COALESCE(
                (SELECT score FROM quiz_state WHERE user_id = ?), 0
            ))
            ''',
            (user_id, username, index, user_id)
        )
        await db.commit()


async def update_score(user_id, score):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            'UPDATE quiz_state SET score = ? WHERE user_id = ?',
            (score, user_id)
        )
        await db.commit()


async def increment_score(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            'UPDATE quiz_state SET score = score + 1 WHERE user_id = ?',
            (user_id,)
        )
        await db.commit()


async def get_score(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute(
            'SELECT score FROM quiz_state WHERE user_id = ?',
            (user_id,)
        ) as cursor:
            result = await cursor.fetchone()
            return result[0] if result else 0


async def get_all_scores():
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute(
            'SELECT username, score FROM quiz_state ORDER BY score DESC'
        ) as cursor:
            return await cursor.fetchall()