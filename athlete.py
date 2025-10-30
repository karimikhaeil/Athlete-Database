
class Athlete:
    athlete_count = 0

    def __init__(self, name, age, country=None, salary=None):
        self.name = name
        self.age = int(age)
        self.country = country
        self.salary = float(salary) if salary else None

        Athlete.athlete_count += 1
        print(f"Athlete '{self.name}', {self.age} created; total #of athletes {Athlete.athlete_count}.")

    def printStats(self):
        pass  

    def printEndorsement(self):
        pass  
