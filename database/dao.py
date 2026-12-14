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
                                SELECT alb.artist_id art1 , alb.artist_id art2, COUNT DISTINCT(*) as generecomune 
                                FROM  track t, album alb1, album alb2
                                WHERE t.album_id = alb1.id and t.artist_id = alb2.id
                                GROUP BY art1, art2
                                
                                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result


