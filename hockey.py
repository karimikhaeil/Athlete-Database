
from enum import Enum
from athlete import Athlete

class HockeyPosition(Enum):
    Forward = "Forward"
    Defenseman = "Defenseman"
    Goalie = "Goalie"

class HockeyPlayer(Athlete):
    hockey_count = 0

    def __init__(self, name, age, country=None, salary=None, position=None,
                 goals_scored=None, stick_brand=None, skates_size=None):

        super().__init__(name, int(age), country, float(salary) if salary else None)

        self.position = HockeyPosition[position] if position else None
        self.goals_scored = int(goals_scored) if goals_scored else 0
        self.stick_brand = stick_brand
        self.skates_size = int(skates_size) if skates_size else None

        HockeyPlayer.hockey_count += 1
        print(f"Hockey Player '{self.name}', {self.age} created; total #of hockey players {HockeyPlayer.hockey_count}.")

    def printStats(self):
        print(f"{self.name} | Age: {self.age} | Position: {self.position.name if self.position else 'N/A'} | "
              f"Goals: {self.goals_scored} | Stick: {self.stick_brand or 'N/A'} | Skates: {self.skates_size or 'N/A'}")

    def __str__(self):
        return (
            f"HockeyPlayer: {self.name}, {self.age}, {self.country or ''}, {self.salary if self.salary is not None else ''}, "
            f"{self.position.name if self.position else ''}, {self.goals_scored}, "
            f"{self.stick_brand or ''}, {self.skates_size if self.skates_size is not None else ''}"
        )

    @staticmethod
    def parse(line):
        parts = line.strip().split(":", 1)[1].split(",")

        while len(parts) < 8:
            parts.append(None)

        return HockeyPlayer(*[p.strip() if p else None for p in parts])
