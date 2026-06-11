# Music Library System

A Python-based music library system designed to encapsulate individual songs and maintain global library insights, such as total song counts, unique artists, unique genres, and occurrences per artist and genre.

This library is built with class attributes and class methods that dynamically track and update global state as new songs are created.

## Features

- **Individual Song Representation**: Encapsulates essential song attributes including name, artist, and genre.
- **Global Insights**:
  - Keeps a running count of all created song objects (`count`).
  - Maintains a collection of unique artists (`artists`) and genres (`genres`).
  - Tracks the frequency distribution of songs across genres (`genre_count`) and artists (`artist_count`/`artists_count`).
- **Automated Hooks**: Updates global analytics automatically upon instantiation of any `Song` object.

## Class Details

### Instance Attributes
- `name` (str): The name of the song.
- `artist` (str): The artist of the song.
- `genre` (str): The genre of the song.

### Class Attributes
- `count` (int): Total number of songs created.
- `genres` (list[str]): List of unique genres in the library.
- `artists` (list[str]): List of unique artists in the library.
- `genre_count` (dict[str, int]): Dictionary mapping genres to their respective song count.
- `artist_count` (dict[str, int]): Dictionary mapping artists to their respective song count.
- `artists_count` (dict[str, int]): Same as `artist_count` (maintained for compatibility).

### Class Methods
- `add_song_to_count()`: Increments the total song count by one.
- `add_to_genres(genre)`: Adds a genre to the unique genres list.
- `add_to_artists(artist)`: Adds an artist to the unique artists list.
- `add_to_genre_count(genre)`: Increments the count for a genre in the analytics dictionary.
- `add_to_artists_count(artist)`: Increments the count for an artist in the analytics dictionaries.

## Installation & Setup

1. Make sure you have `pipenv` installed.
2. Install dependencies:
   ```bash
   pipenv install
   ```

## Running Tests

To run the unit tests and verify the code:
```bash
pipenv run pytest --assert=plain
```

## Verification

All 6 test cases pass successfully. See the verification screenshot below:

![Completed Work Screenshot](completed_work_screenshot.png)
