from playwright.sync_api import Page, expect

# Tests for your routes go here

# == Albums Routes Here ==

# GET /albums
# returns the list of albums
# @app.route('/albums', methods=['GET'])
# def get_albums():
#     connection = get_flask_database_connection(app)
#     repository = AlbumRepository(connection)
#     return "\n".join([
#         str(album) for album in repository.all()
#     ])

# GET /albums/1
# returns a single album
# @app.route('/albums/<int:id>', methods=['GET'])
# def get_single_album(id):
#     connection = get_flask_database_connection(app)
#     repository = AlbumRepository(connection)
#     return str(repository.find(id))

# Post /albums
# post a new album
# @app.route('/albums', methods=['POST'])
# def create_single_album():
#     connection = get_flask_database_connection(app)
#     repository = AlbumRepository(connection)

#     new_album = Album(None, request.form['title'], request.form['release_year'], request.form['artist_id'])
    
#     album = repository.create(new_album)
#     return "The Album was added successfully"

# DELETE /albums/1
# delete an album
# @app.route('/albums/<int:id>', methods=['DELETE'])
# def delete_a_single_album(id):
#     connection = get_flask_database_connection(app)
#     repository = AlbumRepository(connection)

#     repository.delete(id)
#     return "The Album was deleted successfully"


# == Artists Routes Here ==
#
# Get /artists
# returns 200 ok and all artists
# @app.route('/artists', methods=['GET'])
# def get_all_artist():
#     connection = get_flask_database_connection(app)
#     artist_repository = ArtistRepository(connection)

#     return "\n".join([
#         str(artist) for artist in artist_repository.all()
#     ])

#Post /artists
#return 200 ok and all artists plus new addition
#returns string confirmation
# @app.route('/artists', methods=['POST'])
# def add_new_artist():
#     connection = get_flask_database_connection(app)
#     artist_repository = ArtistRepository(connection)
#     new_artist = Artist(None, request.form['name'], request.form['genre'])
#     artist = artist_repository.create(new_artist)
#     return "New artist added successfully."



# === Example Code Below ===

"""
We can get an emoji from the /emoji page
"""
def test_get_emoji(page, test_web_address): # Note new parameters
    # We load a virtual browser and navigate to the /emoji page
    page.goto(f"http://{test_web_address}/emoji")

    # We look at the <strong> tag
    strong_tag = page.locator("strong")

    # We assert that it has the text ":)"
    expect(strong_tag).to_have_text(":)")

# === End Example Code ===
