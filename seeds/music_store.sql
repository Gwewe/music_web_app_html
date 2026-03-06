-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.
-- First, we must delete (drop) all our tables
--
--
--
DROP TABLE IF EXISTS artists cascade;
DROP SEQUENCE IF EXISTS artists_id_seq;
DROP TABLE IF EXISTS albums;
DROP SEQUENCE IF EXISTS albums_id_seq;
--
-- Then, we recreate them
--
--
-- Artist table
--
--
CREATE SEQUENCE IF NOT EXISTS artists_id_seq;
CREATE TABLE artists (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    genre VARCHAR(255)
);
--
--
-- Albums table
--
--
CREATE SEQUENCE IF NOT EXISTS albums_id_seq;
CREATE TABLE albums (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255),
    release_year int,
    -- The foreign key name is always {other_table_singular}_id
    artist_id int,
    constraint fk_artists foreign key(artist_id) references artists(id) on delete cascade
);
--
--
--
-- Finally, we add any records that are needed for the tests to run in the artists table
--
--
INSERT INTO artists (name, genre)
VALUES ('John Coltrane', 'Jazz');
--
INSERT INTO artists (name, genre)
VALUES ('Ella Fitzgerald and Louis Armstrong', 'Jazz');
--
INSERT INTO artists (name, genre)
VALUES ('Gregory Porter', 'Jazz');
--
INSERT INTO artists (name, genre)
VALUES ('Sarah Vaughan', 'Jazz');
--
INSERT INTO artists (name, genre)
VALUES ('Masego', 'Jazz');
-- 
--
--
--
--
-- Finally, we add any records that are needed for the tests to run in the albums table
--
--
INSERT INTO albums (title, release_year, artist_id)
VALUES ('Blue Train', 1957, 1);
--Artist John Coltrane
INSERT INTO albums (title, release_year, artist_id)
VALUES ('Ella & Louis', 1956, 2);
-- Arstist Ella Fitzgerald and Louis Armstrong
INSERT INTO albums (title, release_year, artist_id)
VALUES ('Be Good', 2012, 3);
-- Gregory Porter
INSERT INTO albums (title, release_year, artist_id)
VALUES ('Sarah Vaughan with Clifford Brown', 1955, 4);
--Sarah Vaughan
INSERT INTO albums (title, release_year, artist_id)
VALUES ('Lady Lady', 2018, 5);
-- Masego