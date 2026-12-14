from database.dao import DAO

dao = DAO()
artisti = dao.get_all_artists()
dict_artisti = {a.id: a for a in artisti}
artisti_con_almeno_5_album = dao.get_artist_num_album(5, dict_artisti)
print(artisti_con_almeno_5_album)
