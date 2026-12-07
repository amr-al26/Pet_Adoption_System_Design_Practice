import date as Date


class Application:
    def __init__(self, adopter, pet, notes, shelter):
        self.adopter = adopter
        self.pet = pet
        self.notes = notes
        self.date = Date.now()
        self._application_status = "pending"
        adopter.add_application(self)
        shelter.add_application(self)

    @property
    def application_status(self):
        return self._application_status

    def set_status(self):
        if self.adopter.is_eligible and self.pet.is_adoptable:
            self.application_status = "accepted"
            self.pet.adopt()
        else:
            self.application_status = "rejected"
