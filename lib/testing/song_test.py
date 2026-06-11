#!/usr/bin/env python3

import pytest
from song import Song

@pytest.fixture(autouse=True)
def reset_song_state():
    """
    Resets the Song library state before each test to ensure test isolation.
    Adds the base set of songs required by the test suite.
    """
    Song.reset_library()
    Song("99 Problems", "Jay Z", "Rap")
    Song("Halo", "Beyonce", "Pop")
    Song("Smells Like Teen Spirit", "Nirvana", "Rock")

class TestSong:
    '''Class "Song" in song.py'''

    def test_saves_name_artist_genre(self):
        '''instantiates with a name, artist, and genre.'''
        out_of_touch = Song("Out of Touch", "Hall and Oates", "Pop")
        assert(out_of_touch.name == "Out of Touch")
        assert(out_of_touch.artist == "Hall and Oates")
        assert(out_of_touch.genre == "Pop")

    def test_has_song_count(self):
        '''counts the total number of Song objects.'''
        assert(Song.count == 3)
        Song("Sara Smile", "Hall and Oates", "Pop")
        assert(Song.count == 4)

    def test_has_genres(self):
        '''keeps track of all Song genres.'''
        assert("Rap" in Song.genres)
        assert("Pop" in Song.genres)
        assert("Rock" in Song.genres)

    def test_has_artists(self):
        '''keeps track of all Song artists.'''
        Song("Out of Touch", "Hall and Oates", "Pop")
        assert("Jay Z" in Song.artists)
        assert("Beyonce" in Song.artists)
        assert("Hall and Oates" in Song.artists)
        
    def test_has_genre_count(self):
        '''keeps count of Songs for each genre.'''
        # Add extra songs to match original test expectations (Pop=3)
        Song("Out of Touch", "Hall and Oates", "Pop")
        Song("Sara Smile", "Hall and Oates", "Pop")
        assert(Song.genre_count["Rap"] == 1)
        assert(Song.genre_count["Pop"] == 3)
        assert(Song.genre_count["Rock"] == 1)

    def test_has_artist_count(self):
        '''keeps count of Songs for each artist.'''
        # Add extra songs to match original test expectations (Hall and Oates=2)
        Song("Out of Touch", "Hall and Oates", "Pop")
        Song("Sara Smile", "Hall and Oates", "Pop")
        assert(Song.artist_count["Jay Z"] == 1)
        assert(Song.artist_count["Beyonce"] == 1)
        assert(Song.artist_count["Nirvana"] == 1)
        assert(Song.artist_count["Hall and Oates"] == 2)
