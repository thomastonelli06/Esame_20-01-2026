from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:
    def __init__(self):

        self._artists = {}
        self._archi_artists = []

    @staticmethod
    def get_all_artists(self):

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


        for a in result:
            self._artists[a.id] = a
        return result

    def get_artist_num_album(self, n_alb, dict_artisti):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                        SELECT alb.artist_id
                        FROM album alb
                        WHERE a.id = album.artist_id
                        GROUP BY alb.artist.id
                        HAVING COUNT(*) >= %s
                        """
        cursor.execute(query, (n_alb,))
        for row in cursor:
            artist = dict_artisti[row['artist_id']]
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    def get_archi_artisti(self ):
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """
                                SELECT alb1.artist_id AS art1 , alb2.artist_id AS art2, COUNT DISTINCT(t1.genre_id) AS n_genre 
                                FROM  track t1,track t1 album alb1, album alb2
                                WHERE t1.album_id = alb1.id AND t2.album_id = alb2.id AND alb1.artist_id < alb2.artist_id
                                GROUP BY alb1.artist_id, alb2.artist_id
                                
                                """
        cursor.execute(query)
        for row in cursor:
            art1 = self._artists[row['art1']]
            art2 = self._artists[row['art2']]
            n_genre = row['n_genre']
            result.append(art1, art2, n_genre)
            self._archi_artists.append((art1, art2, n_genre))
        cursor.close()
        conn.close()
        return result


