# Music Player — Product Backlog

## 01. My First Song (Variables and Dictionaries)
- [ ] Store a song's title and artist
- [ ] Store a song's duration
- [ ] Group song information into a dictionary
- [ ] Display song information
- [ ] Update song information
- [ ] Experiment with additional song attributes

## 02. My Music Collection (Lists and Dictionaries)
- [ ] Store multiple songs
- [ ] Access a song by its position
- [ ] Add a new song
- [ ] Remove the most recently added song
- [ ] View the most recently added song
- [ ] Count the number of songs
- [ ] Experiment with different collection operations

## 03. A Standard Song (Classes and Objects)
- [ ] Define a `Song` class
- [ ] Create individual `Song` objects
- [ ] Assign information to a song
- [ ] Access a song's information
- [ ] Modify a song's information
- [ ] Replace song dictionaries with song objects
- [ ] Experiment with creating different songs

## 04. Easier Song Registration (Constructors and Attributes)
- [ ] Create a song by providing its title and artist
- [ ] Include the song's duration during creation
- [ ] Support optional album information
- [ ] Support optional genre information
- [ ] Provide default values for missing optional information
- [ ] Create songs using keyword arguments
- [ ] Experiment with alternative song attributes

## 05. Song Information Cards (Methods and Rich)
- [ ] Display song information through a dedicated method
- [ ] Introduce Rich for formatted console output
- [ ] Display a song using a Rich panel
- [ ] Format duration into minutes and seconds
- [ ] Customize the appearance of a song card
- [ ] Customize how a song appears when printed
- [ ] Experiment with different song card designs

## 06. Favorite Songs (Methods and State)
- [ ] Assign a default favorite status to new songs
- [ ] Mark a song as a favorite
- [ ] Remove a song from favorites
- [ ] Retrieve a song's favorite status
- [ ] Display favorite status on the song card
- [ ] Verify that favoriting one song does not affect another
- [ ] Experiment with additional song interactions

## 07. Song Ratings (Method Parameters and Return Values)
- [ ] Assign an initial song rating
- [ ] Rate a song
- [ ] Update a song's rating
- [ ] Retrieve a song's rating
- [ ] Display the rating on the song card
- [ ] Reset a song's rating
- [ ] Experiment with different rating representations

## 08. Song Playback Counter (Object State)
- [ ] Simulate playing a song
- [ ] Track how many times a song has been played
- [ ] Increment the play count after playback
- [ ] Display the total play count
- [ ] Reset the play count
- [ ] Verify that each song maintains its own play count

## 09. My First Playlist (Object Relationships)
- [ ] Define a `Playlist` class
- [ ] Create a named playlist
- [ ] Store songs within a playlist
- [ ] Add an existing song to a playlist
- [ ] Remove the most recently added song
- [ ] Retrieve a song by its position
- [ ] Display the number of songs
- [ ] Experiment with different playlist attributes

## 10. Playlist Information (Object Collaboration)
- [ ] Display playlist information
- [ ] Display individual songs from a playlist
- [ ] Display a playlist using a Rich table
- [ ] Rename a playlist
- [ ] Add a playlist description
- [ ] Clear playlist contents
- [ ] Experiment with different playlist layouts

## 11. Multiple Playlists (References and Aggregation)
- [ ] Create multiple independent playlists
- [ ] Add the same song to multiple playlists
- [ ] Update a song shared by multiple playlists
- [ ] Observe changes across playlists
- [ ] Remove a song from one playlist without affecting another
- [ ] Verify that playlist contents remain independent
- [ ] Experiment with shared song references

## 12. My First Music Player (Object Collaboration)
- [ ] Define a `MusicPlayer` class
- [ ] Load a playlist into the player
- [ ] Select a song from the loaded playlist
- [ ] Simulate playing the selected song
- [ ] Display the currently selected song
- [ ] Update a song's play count through the player
- [ ] Replace the loaded playlist
- [ ] Experiment with the player's responsibilities

## 13. Now Playing (State and Behavior)
- [ ] Track the player's playback status
- [ ] Play the selected song
- [ ] Pause playback
- [ ] Resume playback
- [ ] Stop playback
- [ ] Display the current playback status
- [ ] Create a Rich now-playing panel
- [ ] Experiment with different playback displays

## 14. Playback Controls (Encapsulation and Abstraction)
- [ ] Provide dedicated methods for playback controls
- [ ] Move playback state changes into the player
- [ ] Hide internal playback information behind public methods
- [ ] Retrieve playback information through a public interface
- [ ] Separate playback behavior from console presentation
- [ ] Refactor existing playback operations
- [ ] Verify that existing playback behavior is preserved

## 15. Automated Feature Verification (Assertions and Unit Testing)
- [ ] Define expected behavior for existing song features
- [ ] Verify song initialization using assertions
- [ ] Verify favorite status changes using assertions
- [ ] Verify play count changes using assertions
- [ ] Introduce pytest
- [ ] Create automated tests for song creation
- [ ] Create automated tests for song interactions
- [ ] Create automated tests for playlist operations
- [ ] Create automated tests for basic playback
- [ ] Organize tests using Arrange-Act-Assert
- [ ] Observe how a failing test identifies incorrect behavior
- [ ] Fix an intentionally introduced defect
- [ ] Run all existing tests after making changes

## 16. Volume Controls (Encapsulation and Properties)
- [ ] Assign an initial player volume
- [ ] Retrieve the current volume
- [ ] Set the player volume
- [ ] Increase the player volume
- [ ] Decrease the player volume
- [ ] Mute the player
- [ ] Restore the previous volume when unmuting
- [ ] Display volume information
- [ ] Control access to volume using properties
- [ ] Test volume operations

## 17. Better Player Decisions (Conditionals)
- [ ] Determine whether a song is currently selected
- [ ] Determine whether the player is currently playing
- [ ] Prevent playback without a selected song
- [ ] Prevent invalid pause and resume operations
- [ ] Prevent volume from exceeding its maximum
- [ ] Prevent volume from falling below its minimum
- [ ] Display messages appropriate to playback status
- [ ] Test valid and invalid player operations

## 18. Playlist Navigation (Conditionals and Indexing)
- [ ] Select the first song in a playlist
- [ ] Select the last song in a playlist
- [ ] Move to the next song
- [ ] Move to the previous song
- [ ] Detect the beginning of a playlist
- [ ] Detect the end of a playlist
- [ ] Stop playback after the final song
- [ ] Handle empty playlists
- [ ] Test playlist navigation boundaries

## 19. Playback History (Stacks)
- [ ] Record previously played songs
- [ ] Retrieve the most recently played song
- [ ] Return to a previously played song
- [ ] Remove the latest history entry
- [ ] Display playback history
- [ ] Clear playback history
- [ ] Test playback history ordering
- [ ] Experiment with additional history features

## 20. Complete Playlist Views (Loops)
- [ ] Display all songs in a playlist
- [ ] Number songs in a playlist
- [ ] Calculate the total playlist duration
- [ ] Calculate the average song duration
- [ ] Display all favorite songs in a playlist
- [ ] Display all previously played songs
- [ ] Test calculated playlist information

## 21. Interactive Music Player (Loops and User Input)
- [ ] Display a main menu
- [ ] Accept user commands
- [ ] Display available playlists
- [ ] Select a playlist interactively
- [ ] Select a song interactively
- [ ] Control playback interactively
- [ ] Control volume interactively
- [ ] Return to the main menu
- [ ] Keep the application running until the user exits
- [ ] Personalize the console experience

## 22. Interactive Library Management (Functions and Separation of Concerns)
- [ ] Register songs through the console
- [ ] Edit songs through the console
- [ ] Create playlists through the console
- [ ] Rename playlists through the console
- [ ] Add songs to playlists interactively
- [ ] Remove songs from playlists interactively
- [ ] Extract reusable console operations
- [ ] Separate user input from application logic
- [ ] Verify application operations independently of user input

## 23. Reliable User Interactions (Exception Handling)
- [ ] Handle missing required song information
- [ ] Reject invalid song durations
- [ ] Reject invalid song ratings
- [ ] Reject invalid volume levels
- [ ] Handle invalid song selections
- [ ] Handle invalid playlist selections
- [ ] Handle invalid menu options
- [ ] Display helpful error messages
- [ ] Recover from invalid user input
- [ ] Introduce application-specific exceptions
- [ ] Test exceptional behavior

## 24. Podcast Registration (Inheritance)
- [ ] Register a podcast episode
- [ ] Store podcast titles
- [ ] Store podcast hosts
- [ ] Store podcast episode numbers
- [ ] Store podcast durations
- [ ] Display podcast information
- [ ] Identify duplicated information between songs and podcasts
- [ ] Extract shared information into an `Audio` class
- [ ] Reuse shared attributes through inheritance
- [ ] Reuse shared methods through inheritance
- [ ] Initialize shared information using `super()`
- [ ] Verify that existing song features still work

## 25. Mixed-Media Playlists (Polymorphism)
- [ ] Add podcast episodes to existing playlists
- [ ] Support playlists containing songs and podcasts
- [ ] Display songs and podcasts through a common interface
- [ ] Customize podcast information cards
- [ ] Customize song information cards
- [ ] Simulate podcast playback
- [ ] Play songs and podcasts using the same player controls
- [ ] Remove unnecessary audio-type checks
- [ ] Test mixed-media playlist behavior

## 26. Audiobook Support (Extensibility)
- [ ] Register an audiobook
- [ ] Store audiobook authors
- [ ] Store audiobook narrators
- [ ] Store audiobook chapter information
- [ ] Display audiobook information
- [ ] Add audiobooks to existing playlists
- [ ] Simulate audiobook playback
- [ ] Support audiobooks without modifying core player controls
- [ ] Test audiobook compatibility
- [ ] Design and implement an additional audio type independently

## 27. Central Music Library (Collections and Domain Modeling)
- [ ] Define an `AudioLibrary` class
- [ ] Register audio items in a central catalog
- [ ] Assign unique identifiers to audio items
- [ ] Retrieve audio items by identifier
- [ ] Update registered audio items
- [ ] Remove registered audio items
- [ ] Prevent duplicate registrations
- [ ] Create playlists using registered audio items
- [ ] Share registered audio items across playlists
- [ ] Test library operations

## 28. Music Discovery (Searching and Filtering)
- [ ] Search for songs by title
- [ ] Search for songs by artist
- [ ] Search for songs by album
- [ ] Search for podcasts by host
- [ ] Support case-insensitive searches
- [ ] Filter audio items by genre
- [ ] Filter audio items by type
- [ ] Filter favorite audio items
- [ ] Filter audio items by rating
- [ ] Filter audio items by duration
- [ ] Display search results using Rich
- [ ] Test searches with and without matching results

## 29. Organized Music Collections (Sorting and Comparisons)
- [ ] Sort songs by title
- [ ] Sort songs by artist
- [ ] Sort audio items by duration
- [ ] Sort audio items by rating
- [ ] Sort audio items by play count
- [ ] Support ascending and descending ordering
- [ ] Compare songs by their identifying information
- [ ] Introduce custom equality using `__eq__`
- [ ] Introduce custom comparisons using `__lt__`
- [ ] Test sorting and comparison behavior

## 30. Natural Playlist Operations (Object Protocols)
- [ ] Retrieve playlist size using `len()`
- [ ] Access playlist songs using indexing
- [ ] Check whether a playlist contains a song using `in`
- [ ] Iterate directly through playlist contents
- [ ] Combine playlists using the addition operator
- [ ] Determine whether a playlist is empty
- [ ] Test custom playlist operations

## 31. Playlist Duplication (Object Identity and Copying)
- [ ] Duplicate an existing playlist
- [ ] Create a duplicate that shares existing songs
- [ ] Create a duplicate with independent song copies
- [ ] Modify duplicated playlist contents independently
- [ ] Compare shallow and deep copies
- [ ] Verify that duplication behaves as expected
- [ ] Experiment with different duplication strategies

## 32. Audio Import (Class and Static Methods)
- [ ] Register an audio item from a dictionary
- [ ] Register a song from a formatted string
- [ ] Introduce alternative constructors using `@classmethod`
- [ ] Convert audio duration between different units
- [ ] Introduce independent utilities using `@staticmethod`
- [ ] Export audio information as a dictionary
- [ ] Test alternative registration methods
- [ ] Experiment with additional audio formats

## 33. Simplified Audio Models (Dataclasses)
- [ ] Simplify the definition of audio metadata
- [ ] Automatically initialize simple data models
- [ ] Automatically generate readable object representations
- [ ] Automatically compare data models
- [ ] Provide independent default collections
- [ ] Introduce immutable audio identifiers
- [ ] Verify existing behavior after refactoring

## 34. Upcoming Playback (Queues)
- [ ] Queue an audio item for playback
- [ ] View upcoming audio items
- [ ] Retrieve the next queued item
- [ ] Remove queued audio items
- [ ] Prioritize an audio item
- [ ] Clear the playback queue
- [ ] Advance through queued audio items
- [ ] Distinguish playlists from playback queues
- [ ] Test queue ordering

## 35. Playback Preferences (Algorithms)
- [ ] Support sequential playback
- [ ] Support shuffle playback
- [ ] Support repeating a single audio item
- [ ] Support repeating an entire playlist
- [ ] Switch playback modes
- [ ] Display the current playback mode
- [ ] Test playback modes
- [ ] Experiment with custom playback modes

## 36. Replaceable Playback Modes (Strategy Pattern)
- [ ] Separate sequential playback from the player
- [ ] Separate shuffle playback from the player
- [ ] Separate repeat playback from the player
- [ ] Define a common playback strategy interface
- [ ] Switch strategies without modifying the player
- [ ] Introduce a new playback strategy independently
- [ ] Test individual playback strategies

## 37. Playback Progress (State Management)
- [ ] Track the current playback position
- [ ] Display simulated playback progress
- [ ] Skip forward within an audio item
- [ ] Skip backward within an audio item
- [ ] Restart an audio item
- [ ] Adjust playback speed
- [ ] Prevent invalid playback positions
- [ ] Test playback progress operations

## 38. Continue Listening (Persistent Object State)
- [ ] Remember unfinished podcast episodes
- [ ] Remember unfinished audiobooks
- [ ] Resume an unfinished audio item
- [ ] Mark an audio item as completed
- [ ] Restart a completed audio item
- [ ] Display unfinished audio items
- [ ] Test progress restoration

## 39. Save My Music (Serialization and File Handling)
- [ ] Convert audio objects into JSON-compatible information
- [ ] Save registered audio items to a JSON file
- [ ] Save playlists to a JSON file
- [ ] Save favorite audio items
- [ ] Save song ratings
- [ ] Save playback history
- [ ] Save playback preferences
- [ ] Save unfinished audio progress
- [ ] Test saved information

## 40. Restore My Music (Deserialization)
- [ ] Load registered audio items
- [ ] Recreate songs from saved information
- [ ] Recreate podcasts from saved information
- [ ] Recreate audiobooks from saved information
- [ ] Restore playlists
- [ ] Restore shared audio references
- [ ] Restore favorites and ratings
- [ ] Restore playback history
- [ ] Restore playback preferences
- [ ] Handle missing save files
- [ ] Handle corrupted save files
- [ ] Test saving and restoring application state

## 41. Portable Music Collections (Factory and Adapter Patterns)
- [ ] Import music from CSV files
- [ ] Import music from JSON files
- [ ] Recognize different audio types during import
- [ ] Centralize audio object creation
- [ ] Standardize information from different file formats
- [ ] Export music collections to CSV
- [ ] Export music collections to JSON
- [ ] Support additional import formats
- [ ] Test import and export operations

## 42. Listening Activity (Object Composition)
- [ ] Record individual listening sessions
- [ ] Record playback timestamps
- [ ] Record actual listening durations
- [ ] Associate listening sessions with audio items
- [ ] Display recent listening activity
- [ ] Display completed listening sessions
- [ ] Save listening activity
- [ ] Test listening session records

## 43. Listening Statistics (Data Analysis)
- [ ] Calculate total listening time
- [ ] Calculate total playback count
- [ ] Identify frequently played songs
- [ ] Identify frequently played artists
- [ ] Identify frequently played genres
- [ ] Calculate average listening duration
- [ ] Generate daily listening summaries
- [ ] Generate weekly listening summaries
- [ ] Display listening statistics using Rich
- [ ] Export listening statistics
- [ ] Test statistical calculations
- [ ] Experiment with personalized statistics

## 44. Personal Music Profiles (Domain Modeling)
- [ ] Create individual user profiles
- [ ] Switch between user profiles
- [ ] Associate playlists with individual users
- [ ] Maintain user-specific favorites
- [ ] Maintain user-specific ratings
- [ ] Maintain user-specific listening history
- [ ] Maintain user-specific playback preferences
- [ ] Share a central music catalog across users
- [ ] Save and restore user profiles
- [ ] Test user data independence

## 45. Smart Playlists (Composition and Algorithms)
- [ ] Generate playlists from favorite songs
- [ ] Generate playlists from highly rated songs
- [ ] Generate playlists from preferred genres
- [ ] Generate playlists from frequently played songs
- [ ] Generate playlists within a target duration
- [ ] Combine playlist generation criteria
- [ ] Refresh automatically generated playlists
- [ ] Test playlist generation rules
- [ ] Experiment with custom generation rules

## 46. Automatic Activity Updates (Observer Pattern)
- [ ] Notify interested components when playback begins
- [ ] Notify interested components when playback pauses
- [ ] Notify interested components when playback ends
- [ ] Notify interested components when audio changes
- [ ] Automatically update playback history
- [ ] Automatically update listening activity
- [ ] Automatically refresh playback displays
- [ ] Register additional notification listeners
- [ ] Test event notifications

## 47. Undo and Redo (Command Pattern)
- [ ] Record playlist modification operations
- [ ] Undo adding an audio item
- [ ] Undo removing an audio item
- [ ] Undo renaming a playlist
- [ ] Redo a previously undone operation
- [ ] Display operation history
- [ ] Clear operation history
- [ ] Test undo and redo behavior

## 48. Reliable Playback Lifecycle (State Pattern)
- [ ] Standardize available playback states using enumerations
- [ ] Define valid playback transitions
- [ ] Separate stopped-state behavior
- [ ] Separate playing-state behavior
- [ ] Separate paused-state behavior
- [ ] Delegate playback operations to state objects
- [ ] Prevent invalid state transitions
- [ ] Test each playback state independently

## 49. Alternative Player Interfaces (Abstraction and Dependency Injection)
- [ ] Separate console output from application behavior
- [ ] Support plain-text presentation
- [ ] Support Rich presentation
- [ ] Define a common presentation interface
- [ ] Replace presentation components at runtime
- [ ] Introduce abstract base classes
- [ ] Explore structural interfaces using protocols
- [ ] Provide simulated presentation components for testing
- [ ] Verify behavior across different presentation components

## 50. External Music Catalogs (API Integration and Adapters)
- [ ] Search an external music catalog
- [ ] Retrieve external song metadata
- [ ] Retrieve artist information
- [ ] Retrieve album information
- [ ] Retrieve album artwork
- [ ] Convert external metadata into internal audio objects
- [ ] Import external search results
- [ ] Handle unavailable external services
- [ ] Test integrations using simulated responses

## 51. Alternative Library Storage (Repository Pattern)
- [ ] Separate storage from library operations
- [ ] Define a common storage interface
- [ ] Support in-memory storage
- [ ] Support JSON file storage
- [ ] Support SQLite database storage
- [ ] Preserve relationships between stored objects
- [ ] Switch storage implementations
- [ ] Import existing saved libraries into a database
- [ ] Test interchangeable storage implementations

## 52. Real Music Playback (External Libraries)
- [ ] Associate audio items with local audio files
- [ ] Read audio file metadata
- [ ] Play actual audio files
- [ ] Pause actual playback
- [ ] Resume actual playback
- [ ] Stop actual playback
- [ ] Adjust actual playback volume
- [ ] Display real playback progress
- [ ] Automatically advance to the next audio item
- [ ] Handle unavailable audio files
- [ ] Retain simulated playback for automated testing

## 53. Maintainable Application Components (Modules and SOLID)
- [ ] Separate audio models into modules
- [ ] Separate library management into modules
- [ ] Separate playback components into modules
- [ ] Separate presentation components into modules
- [ ] Separate storage components into modules
- [ ] Organize related modules into packages
- [ ] Identify components with excessive responsibilities
- [ ] Remove duplicated application logic
- [ ] Reduce unnecessary dependencies
- [ ] Replace unnecessary inheritance with composition
- [ ] Document public interfaces
- [ ] Add type annotations
- [ ] Verify existing behavior after refactoring

## 54. Advanced Feature Verification (Software Testing)
- [ ] Create reusable test fixtures
- [ ] Test multiple inputs using parametrized tests
- [ ] Test invalid operations and boundary conditions
- [ ] Test interactions between application components
- [ ] Test interchangeable implementations
- [ ] Simulate external dependencies using test doubles
- [ ] Introduce mocking
- [ ] Measure test coverage
- [ ] Identify missing behavioral tests
- [ ] Prevent previously resolved defects from recurring
- [ ] Implement a feature starting from failing tests
- [ ] Practice red-green-refactor

## 55. Alternative User Experiences (Interface Development)
- [ ] Introduce custom console themes
- [ ] Introduce interactive console selections
- [ ] Introduce keyboard shortcuts
- [ ] Introduce interactive progress bars
- [ ] Build a terminal interface using Textual
- [ ] Explore a graphical desktop interface
- [ ] Explore a web-based interface
- [ ] Reuse existing application components
- [ ] Verify that alternative interfaces preserve core behavior

## 56. Make It Your Own (Independent Development)
- [ ] Song lyrics
- [ ] Synchronized lyrics
- [ ] Album collections
- [ ] Artist profiles
- [ ] Artist discographies
- [ ] Favorite artists
- [ ] Favorite albums
- [ ] Playlist folders
- [ ] Collaborative playlists
- [ ] Playlist recommendations
- [ ] Playlist version history
- [ ] Podcast subscriptions
- [ ] Audiobook chapter navigation
- [ ] Audiobook bookmarks
- [ ] Listening goals
- [ ] Sleep timers
- [ ] Personalized listening dashboards
- [ ] Annual listening recaps
- [ ] Music recommendation systems
- [ ] Independently designed features
