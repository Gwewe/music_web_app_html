from lib.album_repository import AlbumRepository
from lib.artist_repository import ArtistRepository
from lib.album import Album

"""
When we call AlbumsRepository#all
We can see all albums
"""
def test_get_all_records(db_connection): 
    db_connection.seed("seeds/music_store.sql")
    repository = AlbumRepository(db_connection) 

    albums = repository.all()

    assert albums == [
        Album(1, "Blue Train", 1957, 1),
        Album(2, "Ella & Louis", 1956, 2),
        Album(3, "Be Good", 2012, 3),
        Album(4, "Sarah Vaughan with Clifford Brown", 1955, 4),
        Album(5, "Lady Lady", 2018, 5)
]

"""
When we call AlbumsRepository#find
We can find a specific album
"""
def test_find_album(db_connection):
    db_connection.seed("seeds/music_store.sql")
    repository = AlbumRepository(db_connection)
    

    albums = repository.find(1)

    assert albums == Album(1, "Blue Train", 1957, 1)

"""
When we call AlbumsRepository#create
We can add a new album
And the #all will list all albums including the new albums
"""
def test_add_album(db_connection):
    db_connection.seed("seeds/music_store.sql")
    album_repository = AlbumRepository(db_connection)
    artist_repository = ArtistRepository(db_connection)

    all_artist = artist_repository.all()
    first_artist = all_artist[0].id

    album_repository.create(Album(None, "Help", 2026, first_artist))
    albums = album_repository.all()

    assert albums == [
        Album(1, "Blue Train", 1957, 1),
        Album(2, "Ella & Louis", 1956, 2),
        Album(3, "Be Good", 2012, 3),
        Album(4, "Sarah Vaughan with Clifford Brown", 1955, 4),
        Album(5, "Lady Lady", 2018, 5),
        Album(6, "Help", 2026, 1)
    ]

"""
When we call AlbumsRepository#delete
We can delete a specific album by their id
And the #all will list all albums excluding the deleted albums
"""
def test_delete_album(db_connection):
    db_connection.seed("seeds/music_store.sql")
    repository = AlbumRepository(db_connection)
    
    repository.delete(5)
    assert repository.all() == [
        Album(1, "Blue Train", 1957, 1),
        Album(2, "Ella & Louis", 1956, 2),
        Album(3, "Be Good", 2012, 3),
        Album(4, "Sarah Vaughan with Clifford Brown", 1955, 4)
    ]

"""
When we call AlbumsRepository#update
We can update a specific albums
And the #all will list all albums including the updated album
"""
def test_update_album(db_connection):
    db_connection.seed("seeds/music_store.sql")
    repository = AlbumRepository(db_connection)

    updated_album = repository.find(2)
    updated_album.release_year = 1960

    assert repository.update(updated_album) is None
    assert repository.all() == [
        Album(1, "Blue Train", 1957, 1),
        Album(2, "Ella & Louis", 1960, 2),
        Album(3, "Be Good", 2012, 3),
        Album(4, "Sarah Vaughan with Clifford Brown", 1955, 4),
        Album(5, "Lady Lady", 2018, 5)
    ]

