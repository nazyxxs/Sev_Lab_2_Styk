from team import Team
from driver import Driver
from principal import Principal

def main():
    # Статичний метод
    Team.welcome_message()
    print()

    team1 = Team("Ferrari", "Italy")
    team2 = Team("Red Bull", "Austria")

    driver1 = Driver("Charles", "Leclerc", "Monaco", "Ferrari", "Italy", 16)
    driver2 = Driver("Max", "Verstappen", "Netherlands", "Red Bull", "Austria", 1)

    principal1 = Principal("Ferrari", "Italy", "Frédéric", "Vasseur", 2023)

    # Виводимо інформацію
    team1.display_team()
    team2.display_team()
    print()

    driver1.display()
    driver2.display()
    print()

    principal1.display()
    print()

    # Оновлюємо країну команди
    print("Updating Ferrari's country...")
    team1.update_country("France")
    team1.display_team()
    print()

    # Поліморфізм:
    all_entities = [team1, driver1, driver2, principal1]
    print("Polymorphism demo:")
    for entity in all_entities:
        entity.display()

if __name__ == "__main__":
    main()
