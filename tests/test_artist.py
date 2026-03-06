from lib.artist import Artist

"""
The artist entity is constructed with a id, name, and genre
"""
def test_artist_constructs_initially():
    artist = Artist(1, "John Coltrane", "Jazz")

    assert artist.id == 1
    assert artist.name == "John Coltrane"
    assert artist.genre == "Jazz"

"""
Two artist with the same value (attribute value) are the same.
"""
def test_artist_are_equal():
    artist1 = Artist(1, "John Coltrane", "Jazz")
    artist2 = Artist(1, "John Coltrane", "Jazz")
    assert artist1 == artist2


"""
The artist entity is formatted nicely
"""
def test_artist_format():
    artist = Artist(1, "John Coltrane", "Jazz")

    assert str(artist) == "Artist(1, John Coltrane, Jazz)"
