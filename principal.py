from team import Team

class Principal(Team):
    def __init__(self, team_name, team_country, first_name, last_name, start_year):
        super().__init__(team_name, team_country)
        self.first_name = first_name
        self.last_name = last_name
        self.start_year = start_year

    def display(self):
        print(f"Principal: {self.first_name} {self.last_name}, Team: {self.team_name}, Since: {self.start_year}")
