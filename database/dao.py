from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_nodi_artista(n_alb, dict_artista):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                        SELECT artist_id
                        FROM album
                        GROUP BY artist_id
                        HAVING COUNT(*) >= %s
                        """
        cursor.execute(query, (n_alb,))
        for row in cursor:
            artist = dict_artista[row['artist_id']]
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_archi(dict_artista):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                                SELECT a1.artist_id AS art1 , a2.artist_id AS art2, COUNT(DISTINCT t1.genre_id) AS peso
                                FROM album a1, album a2 , track t1, track t2 
                                WHERE a1.id = t1.album_id 
                                AND a2.id = t2.album_id 
                                AND t1.genre_id = t2.genre_id
                                AND a1.artist_id < a2.artist_id
                                GROUP BY a1.artist_id, a2.artist_id
                                 
                                
                                
                                
                                """
        cursor.execute(query)
        for row in cursor:
            artist1 = dict_artista[row['art1']]
            artist2 = dict_artista[row['art2']]
            peso = row['peso']

            result.append((artist1,artist2,peso))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artist_dmin(d_minuti, dict_artista):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                        SELECT DISTINCT a.artist_id AS  art
                        FROM track t, album a
                        WHERE a.id = t.album_id 
                        AND t.milliseconds >= %s
                        """
        d_min = d_minuti * 60 * 1000
        cursor.execute(query,(d_min,))
        for row in cursor:
            artist = dict_artista[row['art']]
            result.append(artist)
        cursor.close()
        conn.close()
        return result





