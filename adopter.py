from application import Application


class Adopter:
    def __init__(self, name, email, age, income, accommodation, address):
        self.name = name
        self.email = email
        self.age = age
        self._income = income
        self.accommodation = accommodation
        self.preferences = []
        self.address = address
        self._applications = []

    @property
    def income(self):
        return self._income

    @income.setter
    def income(self, value):
        if value < 0:
            raise ValueError("Income can't be negative")
        self._income = value

    def add_preferences(self, preference):
        self.preferences.append(preference)

    def is_eligible(self):
        return self.income >= 50000 and 17 <= self.age <= 70

    @property
    def applications(self):
        return self._applications

    def add_applications(self, application):
        if not isinstance(application, Application):
            raise TypeError(f"Must be instance of application, not {application}")
        self._applications.append(application)

    def filter_applications(self, match):
        return [
            application for application in self.applications if match(self.applications)
        ]
