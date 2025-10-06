from person import Person
from team import Team

class Driver(Person, Team):
    def __init__(self, first_name, last_name, nationality, team_name, team_country, driver_number):
        Person.__init__(self, first_name, last_name, nationality)
        Team.__init__(self, team_name, team_country)
        self.driver_number = driver_number

    def display(self):
        print(f"Driver: {self.first_name} {self.last_name} ({self.nationality}) — "
              f"Team: {self.team_name}, Driver Number: {self.driver_number}")
