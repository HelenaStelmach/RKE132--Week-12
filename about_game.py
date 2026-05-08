import sqlite3


connection = sqlite3.connect("TopGamesDB.db")
cursor = connection.cursor()

def search_games(keyword):
  
    keyword_lower = keyword.lower()

    cursor.execute(
        """
        SELECT id, name, releaseYear
        FROM Game
        WHERE LOWER(name) LIKE ?
        ORDER BY name;
        """,
        (f"%{keyword_lower}%",)
    )

    return cursor.fetchall()


games = search_games("witch")

for game in games:
    print(game)