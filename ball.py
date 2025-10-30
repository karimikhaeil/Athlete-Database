from athlete import Athlete
from enum import Enum

class BallPlayer(Athlete):
    def __init__(self, name, age, country=None, salary=None, team_name=None, jersey_number=None, endorsement=None):
        super().__init__(name, age, country, salary)
        self.team_name = team_name
        self.jersey_number = jersey_number
        self.endorsement = endorsement
        print(f"Ball Player '{self.name}', {self.age} created.")

    def printEndorsement(self):
        pass


class BasketballPlayer(BallPlayer):
    def __init__(self, name, age, team_name, jersey_number, country=None, salary=None, endorsement=None, three_point_pct=None, rebounds=None):
        super().__init__(name, age, country, salary, team_name, jersey_number, endorsement)
        self.three_point_pct = float(three_point_pct) if three_point_pct else None
        self.rebounds = int(rebounds) if rebounds else None
        print(f"Basketball Player '{self.name}', {self.age} created.")

    def printStats(self):
        print(f"{self.name} (Basketball): {self.rebounds} rebounds, {self.three_point_pct} 3P%")

    def printEndorsement(self):
        if self.endorsement:
            print(f"{self.name} has an endorsement with {self.endorsement}")
        else:
            print(f"{self.name} has no endorsement")

    def __str__(self):
        return (
            f"BasketballPlayer: {self.name}, {self.age}, {self.team_name}, {self.jersey_number}, "
            f"{self.country or ''}, {self.salary if self.salary is not None else ''}, "
            f"{self.endorsement or ''}, {self.three_point_pct if self.three_point_pct is not None else ''}, "
            f"{self.rebounds if self.rebounds is not None else ''}"
        )

    @staticmethod
    def parse(line):
        raw = line.split(":", 1)[1]
        parts = [p.strip() if p.strip() else None for p in raw.split(",")]
        while len(parts) < 9:
            parts.append(None)
        name, age, team_name, jersey_number, country, salary, endorsement, three_point_pct, rebounds = parts
        return BasketballPlayer(name, int(age), team_name, int(jersey_number), country, float(salary) if salary else None,
                                endorsement, three_point_pct, rebounds)


class FootballPlayer(BallPlayer):
    def __init__(self, name, age, team_name, jersey_number, country=None, salary=None, endorsement=None, touchdowns=None, passing_yards=None):
        super().__init__(name, age, country, salary, team_name, jersey_number, endorsement)
        self.touchdowns = int(touchdowns) if touchdowns else None
        self.passing_yards = int(passing_yards) if passing_yards else None
        print(f"Football Player '{self.name}', {self.age} created.")

    def printStats(self):
        print(f"{self.name} (Football): {self.touchdowns} TDs, {self.passing_yards} Yards")

    def printEndorsement(self):
        if self.endorsement:
            print(f"{self.name} has an endorsement with {self.endorsement}")
        else:
            print(f"{self.name} has no endorsement")

    def __str__(self):
        return (
            f"FootballPlayer: {self.name}, {self.age}, {self.team_name}, {self.jersey_number}, "
            f"{self.country or ''}, {self.salary if self.salary is not None else ''}, "
            f"{self.endorsement or ''}, {self.touchdowns if self.touchdowns is not None else ''}, "
            f"{self.passing_yards if self.passing_yards is not None else ''}"
        )

    @staticmethod
    def parse(line):
        raw = line.split(":", 1)[1]
        parts = [p.strip() if p.strip() else None for p in raw.split(",")]
        while len(parts) < 9:
            parts.append(None)
        name, age, team_name, jersey_number, country, salary, endorsement, touchdowns, passing_yards = parts
        return FootballPlayer(name, int(age), team_name, int(jersey_number), country, float(salary) if salary else None,
                              endorsement, touchdowns, passing_yards)
