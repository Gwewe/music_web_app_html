from lib.artist_repository import ArtistRepository
from lib.artist import Artist

"""
When we call ArtistRepository#all
We can see all artists
"""
def test_get_all_artist(db_connection):
    db_connection.seed("seeds/music_store.sql")
    artist_repository = ArtistRepository(db_connection)

    artists = artist_repository.all()

    assert artists == [
        Artist(1, "John Coltrane", "Jazz"),
        Artist(2, "Ella Fitzgerald and Louis Armstrong", "Jazz"),
        Artist(3, "Gregory Porter", "Jazz"),
        Artist(4, "Sarah Vaughan", "Jazz"),
        Artist(5, "Masego", "Jazz")
    ]

"""
When we call ArtistRepository#find
We can find a specific artist
"""
def test_find_artist(db_connection):
    db_connection.seed("seeds/music_store.sql")
    repository = ArtistRepository(db_connection)
    

    artist_found = repository.find(1)

    assert artist_found == Artist(1, "John Coltrane", "Jazz")


"""
When we call ArtistRepository#create
We can add a new artist
And the #all will list all artist including the new artist
"""
def test_add_new_artists(db_connection):
    db_connection.seed("seeds/music_store.sql")
    artist_repository = ArtistRepository(db_connection)

    artist_repository.create(Artist(None, "Jacob Banks", "Jazz"))

    artists = artist_repository.all()

    assert artists == [
        Artist(1, "John Coltrane", "Jazz"),
        Artist(2, "Ella Fitzgerald and Louis Armstrong", "Jazz"),
        Artist(3, "Gregory Porter", "Jazz"),
        Artist(4, "Sarah Vaughan", "Jazz"),
        Artist(5, "Masego", "Jazz"),
        Artist(6, "Jacob Banks", "Jazz")
    ]

"""
When we call ArtistRepository#delete
We can delete a specific artist by their id
And the #all will list all artist excluding the specified artist
"""
def test_delete_an_artist(db_connection):
    db_connection.seed("seeds/music_store.sql")
    artist_repository = ArtistRepository(db_connection)

    artist_repository.delete(4)
    artists = artist_repository.all()

    assert artists == [
        Artist(1, "John Coltrane", "Jazz"),
        Artist(2, "Ella Fitzgerald and Louis Armstrong", "Jazz"),
        Artist(3, "Gregory Porter", "Jazz"),
        Artist(5, "Masego", "Jazz")
    ]

"""
When we call ArtistRepository#update
We can update a specific artist
And the #all will list all artist including the updated artist
"""
def test_update_artist(db_connection):
    db_connection.seed("seeds/music_store.sql")
    artist_repository = ArtistRepository(db_connection)

    updated_artist = artist_repository.find(3)
    updated_artist.name = "Test 1 Updated"

    assert artist_repository.update(updated_artist) is None
    assert artist_repository.all() == [
        Artist(1, "John Coltrane", "Jazz"),
        Artist(2, "Ella Fitzgerald and Louis Armstrong", "Jazz"),
        Artist(3, "Test 1 Updated", "Jazz"),
        Artist(4, "Sarah Vaughan", "Jazz"),
        Artist(5, "Masego", "Jazz")
    ]