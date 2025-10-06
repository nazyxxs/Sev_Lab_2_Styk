class Team:
    def __init__(self, name, country):
        self.__name = name
        self.__country = country

    @property
    def team_name(self):
        return self.__name

    @team_name.setter
    def team_name(self, value):
        self.__name = value

    @property
    def team_country(self):
        return self.__country

    def display_team(self):
        print(f"Team name: {self.team_name} , country: {self.team_country}")

    def display(self):
        self.display_team()

    def update_country(self, country):
        self.__country = country

    @staticmethod
    def welcome_message():
        print("Welcome to Formula 1 team management system!")
