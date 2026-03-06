from lib.album import Album
"""
Initally, the album 
constructs with an id, title, release_year, and artist_id
"""
def test_album_constructs_with_all_attribute():
    album = Album(1, "This is a title", 1956, 1)
    assert album.id == 1
    assert album.title == "This is a title"
    assert album.release_year == 1956
    assert album.artist_id == 1


"""
Two album with the same values are the same
"""
def test_album_are_equal():
    album1 = Album(1, "This is a title", 1956, 1)
    album2 = Album(1, "This is a title", 1956, 1)

    assert album1 == album2


"""
The album can be formatted nicely
"""
def test_album_format_nicely():
    album = Album(1, "This is a title", 1956, 1)

    assert str(album) == "Album(1, This is a title, 1956, 1)"