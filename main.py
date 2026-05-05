class WorldBuilder:
    def __init__(self):
        self.world = {
            'continents': [],
            'oceans': [],
            'mountains': [],
            'rivers': []
        }

    def add_continent(self, name, size):
        self.world['continents'].append({'name': name, 'size': size})

    def add_ocean(self, name, size):
        self.world['oceans'].append({'name': name, 'size': size})

    def add_mountain(self, name, height):
        self.world['mountains'].append({'name': name, 'height': height})

    def add_river(self, name, length):
        self.world['rivers'].append({'name': name, 'length': length})

    def print_world(self):
        print("World:")
        print("Continents:")
        for continent in self.world['continents']:
            print(f"- {continent['name']}: {continent['size']} km^2")
        print("Oceans:")
        for ocean in self.world['oceans']:
            print(f"- {ocean['name']}: {ocean['size']} km^2")
        print("Mountains:")
        for mountain in self.world['mountains']:
            print(f"- {mountain['name']}: {mountain['height']} m")
        print("Rivers:")
        for river in self.world['rivers']:
            print(f"- {river['name']}: {river['length']} km")

class Continent:
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.countries = []

    def add_country(self, name, population):
        self.countries.append({'name': name, 'population': population})

    def print_continent(self):
        print(f"Continent: {self.name}")
        print(f"Size: {self.size} km^2")
        print("Countries:")
        for country in self.countries:
            print(f"- {country['name']}: {country['population']} people")

class Country:
    def __init__(self, name, population):
        self.name = name
        self.population = population
        self.cities = []

    def add_city(self, name, population):
        self.cities.append({'name': name, 'population': population})

    def print_country(self):
        print(f"Country: {self.name}")
        print(f"Population: {self.population} people")
        print("Cities:")
        for city in self.cities:
            print(f"- {city['name']}: {city['population']} people")

world = WorldBuilder()
world.add_continent('Asia', 44579200)
world.add_continent('Africa', 30255000)
world.add_ocean('Pacific', 155.6 * 10**6)
world.add_ocean('Atlantic', 85.1 * 10**6)
world.add_mountain('Mount Everest', 8849)
world.add_mountain('K2', 8611)
world.add_river('Nile', 6853)
world.add_river('Amazon', 6400)

asia = Continent('Asia', 44579200)
asia.add_country('China', 1439323776)
asia.add_country('India', 1380004385)

china = Country('China', 1439323776)
china.add_city('Beijing', 21540000)
china.add_city('Shanghai', 24250000)

world.print_world()
asia.print_continent()
china.print_country()