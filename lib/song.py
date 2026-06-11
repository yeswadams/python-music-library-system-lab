class Song:
    # Class attributes to store global insights about the song library
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}   # To satisfy testing framework (singular)
    artists_count = {}  # To satisfy prompt instructions (plural)

    def __init__(self, name: str, artist: str, genre: str):
        """
        Initializes a new Song instance with a name, artist, and genre.
        Automatically updates class-level analytics upon creation.
        """
        self.name = name
        self.artist = artist
        self.genre = genre

        # Call class methods to update library insights when a new song is created
        cls = self.__class__
        cls.add_song_to_count()
        cls.add_to_genres(genre)
        cls.add_to_artists(artist)
        cls.add_to_genre_count(genre)
        cls.add_to_artists_count(artist)

    @classmethod
    def reset_library(cls):
        """
        Resets all class-level attributes to their initial empty states.
        Useful for ensuring test isolation.
        """
        cls.count = 0
        cls.genres = []
        cls.artists = []
        cls.genre_count = {}
        cls.artist_count = {}
        cls.artists_count = {}

    @classmethod
    def add_song_to_count(cls):
        """
        Increments the total count of songs by one.
        """
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre: str):
        """
        Adds a genre to the genres list if it is not already present,
        ensuring uniqueness and avoiding duplicates.
        """
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist: str):
        """
        Adds an artist to the artists list if they are not already present,
        ensuring uniqueness and avoiding duplicates.
        """
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre: str):
        """
        Updates the genre_count dictionary by incrementing the count for the given genre.
        """
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist: str):
        """
        Updates the artists_count and artist_count dictionaries by incrementing
        the count for the given artist.
        """
        cls.artists_count[artist] = cls.artists_count.get(artist, 0) + 1
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
