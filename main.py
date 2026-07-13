class ArtGallery:
    def __init__(self, gallery_name, location):
        self.gallery_name = gallery_name
        self.location = location
        self.artworks = []
        print(f"Art Gallery '{self.gallery_name}' in {self.location} is ready!")
    def add_artwork(self, artwork):
        self.artworks.append(artwork)
        print(f"'{artwork}' added successfully.")
    def remove_artwork(self, artwork):
        if artwork in self.artworks:
            self.artworks.remove(artwork)
            print(f"'{artwork}' removed successfully.")
        else:
            print(f"'{artwork}' not found.")
    def display_artworks(self):
        print(f"\n--- {self.gallery_name} Art Collection ---")
        if self.artworks:
            for i, artwork in enumerate(self.artworks, 1):
                print(f"{i}. {artwork}")
        else:
            print("No artworks available.")
    def __del__(self):
        print(f"Art Gallery '{self.gallery_name}' has been closed. Goodbye!")
gallery = ArtGallery("National Art Gallery", "Kathmandu")
while True:
    print("\n===== Art Gallery Menu =====")
    print("1. Add Artwork")
    print("2. Remove Artwork")
    print("3. View Artworks")
    print("4. Delete Gallery & Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        artwork = input("Enter artwork name: ")
        gallery.add_artwork(artwork)
    elif choice == "2":
        artwork = input("Enter artwork to remove: ")
        gallery.remove_artwork(artwork)
    elif choice == "3":
        gallery.display_artworks()
    elif choice == "4":
        del gallery
        break
    else:
        print("Invalid choice! Please enter 1, 2, 3, or 4.")