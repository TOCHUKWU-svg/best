class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration
        self.play_count = 0

    def play(self):
        self.play_count += 1
        return f"{self.title} by {self.artist} is playing"

    def pause(self):
        return f"{self.title} by {self.artist} is paused"

    def displayDetails(self):
        return (f"\nThe details of the song are as follows:\n"
                f"Title: {self.title}\n"
                f"Artist: {self.artist}\n"
                f"Duration: {self.duration} seconds\n"
                f"Play count: {self.play_count}")


# Test Program

# First song (given in the question)
song1 = Song("With You", "Davido", 140)

# Second song (attributes of your choice)
song2 = Song("Calm Down", "Rema", 180)

# Testing song1
print(song1.play())
print(song1.pause())
print(song1.play())
print(song1.displayDetails())

print("\n" + "="*40 + "\n")

# Testing song2
print(song2.play())
print(song2.pause())
print(song2.play())
print(song2.displayDetails())
