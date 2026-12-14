from database.DB_connect import DBConnect
from model.artist import Artist


class DAO:
    def __init__(self):
        self._artists = {}

    def get_all_artists(self):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        try:
            cursor.execute(query)
            for row in cursor:
                artist = Artist(id=row['id'], name=row['name'])
                result.append(artist)
        finally:
            cursor.close()
            conn.close()

        self._artists = {a.id: a for a in result}
        return result

    def get_artist_num_album(self, n_alb, dict_artisti):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT alb.artist_id
                FROM album alb
                GROUP BY alb.artist_id
                HAVING COUNT(*) >= %s
                """
        try:
            cursor.execute(query, (n_alb,))
            for row in cursor:
                artist = dict_artisti[row['artist_id']]
                result.append(artist)
        finally:
            cursor.close()
            conn.close()
        return result

    def get_archi_artisti(self):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT alb1.artist_id AS art1, alb2.artist_id AS art2,
                       COUNT(DISTINCT t1.genre_id) AS n_genre
                FROM track t1, track t2, album alb1, album alb2
                WHERE t1.album_id = alb1.id
                  AND t2.album_id = alb2.id
                  AND t1.genre_id = t2.genre_id
                  AND alb1.artist_id < alb2.artist_id
                GROUP BY alb1.artist_id, alb2.artist_id
                """
        try:
            cursor.execute(query)
            for row in cursor:
                art1 = self._artists[row['art1']]
                art2 = self._artists[row['art2']]
                n_genre = row['n_genre']
                result.append((art1, art2, n_genre))
        finally:
            cursor.close()
            conn.close()
        return result
