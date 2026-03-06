from lib.album import Album

class AlbumRepository:
    def __init__(self, connection):
        self._connection = connection

    
    def all(self):
        album_rows = self._connection.execute('SELECT * FROM albums ORDER BY id ASC')
        albums = []
        for row in album_rows:
            item = Album(row['id'], row['title'], row['release_year'], row['artist_id'])
            albums.append(item)
        return albums
    
    def find(self, albums_id):
        albums_rows = self._connection.execute('SELECT * FROM albums WHERE id = %s', [albums_id])
        row = albums_rows[0]
        return Album(row['id'], row['title'], row['release_year'], row['artist_id'])
    
    def create(self, album):
        self._connection.execute('INSERT INTO albums (title, release_year, artist_id) VALUES (%s, %s, %s)', [album.title, album.release_year, album.artist_id])
        return None
    
    def delete(self, albums_id):
        self._connection.execute('DELETE FROM albums WHERE id = %s', [albums_id])

    def update(self, album):
        self._connection.execute(
            'UPDATE albums SET title = %s, release_year = %s, artist_id = %s WHERE id = %s', [album.title, album.release_year, album.artist_id, album.id]
        )
        return None
