from application import Application


class Shelter:
    def __init__(self, location, capacity):
        self.location = location
        self.capacity = capacity
        self._pets = []
        self._applications = []

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if value < 1:
            raise ValueError(f"Capacity must be more than 1, not {value}")
        self._capacity = value

    @property
    def pets(self):
        return self._pets

    def add_pet(self, pet):
        if len(self.pets) >= self.capacity:
            raise ValueError("The shelter is full")
        if pet in self.pets:
            raise ValueError(f"{pet.name} is already in the shelter")
        self.pets.append(pet)

    @property
    def applications(self):
        return self._applications

    def add_applications(self, application):
        if not isinstance(application, Application):
            raise TypeError(f"Must be instance of application, not {application}")
        self._applications.append(application)

    def remove_pet(self, pet):
        if not pet in self.pets:
            raise ValueError(f"{pet.name} is not in the shelter")
        self.pets.remove(pet)

    def filter_pets_by_breed(self, breed):
        return [pet for pet in self.pets if pet.breed == breed]
