from lib.artist import Artist

class ArtistRepository:
    def __init__(self, connection):
        self._connection = connection
    
    def all(self):
        artist_rows = self._connection.execute(
            'SELECT * FROM artists ORDER BY id ASC'
        )
        artists = []
        for row in artist_rows:
            item = Artist(row['id'], row['name'], row['genre'])
            artists.append(item)
        return artists
    
    def find(self, artist_id):
        artist_rows = self._connection.execute(
            'SELECT * FROM artists WHERE id = %s', [artist_id]
        )
        result = artist_rows[0]
        return Artist(result['id'], result['name'], result['genre'])


    def create(self, artist):
        self._connection.execute(
            'INSERT INTO artists (name, genre) VALUES (%s, %s)', [artist.name, artist.genre]
        )
        return None
    
    def delete(self, artist_id):
        self._connection.execute(
            'DELETE FROM artists WHERE id = %s', [artist_id]
        )
        return None
    
    def update(self, artist):
        self._connection.execute(
            'UPDATE artists SET name = %s, genre = %s WHERE id = %s', [artist.name, artist.genre, artist.id]
        )
        return None