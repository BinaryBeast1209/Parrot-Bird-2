class Bird:

    def __init__(self, pet_name, years):
        self.pet_name = pet_name
        self.years = years

    def perform_song(self, title):
        return f"{self.pet_name} sings {title}"

    def perform_dance(self):
        return f"{self.pet_name} is dancing now"


b = Bird("Blu", 10)

print(b.perform_song("'Happy'"))
print(b.perform_dance())
