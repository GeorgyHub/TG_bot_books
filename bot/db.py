import asyncpg
from bot.config import DB_CONFIG

pool: asyncpg.Pool | None = None

async def init_db():
    global pool
    pool = await asyncpg.create_pool(**DB_CONFIG)

    async with pool.acquire() as conn:
        await conn.execute("""
        CREATE TABLE IF NOT EXISTS books(
            id SERIAL PRIMARY KEY,
            title TEXT,
            image TEXT,
            author TEXT,
            description TEXT,
            file_path TEXT,
            format TEXT
        );
        """)

def _check_pool():
    if pool is None:
        raise RuntimeError("Database pool is not initialized")

async def search_books(query: str):
    _check_pool()
    async with pool.acquire() as conn:
        return await conn.fetch("""
            SELECT id, image, title, author
            FROM books
            WHERE title ILIKE $1 OR author ILIKE $1
        """, f"%{query}%")

async def get_book(book_id: int):
    _check_pool()
    async with pool.acquire() as conn:
        return await conn.fetchrow(
            "SELECT * FROM books WHERE id = $1", book_id
        )

async def close_db():
    if pool:
        await pool.close()

