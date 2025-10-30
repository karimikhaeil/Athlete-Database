
from athlete import Athlete

class Swimmer(Athlete):
    swimmer_count = 0

    def __init__(self, name, age, stroke_style, country=None, salary=None, personal_best_time=None):
        super().__init__(name, age, country, salary)

        self.stroke_style = stroke_style
        self.personal_best_time = float(personal_best_time) if personal_best_time else None

        Swimmer.swimmer_count += 1
        print(f"Swimmer '{self.name}', {self.age} created; total #of swimmers {Swimmer.swimmer_count}.")

    def printStats(self):
        print(f"{self.name} | Age: {self.age} | Stroke: {self.stroke_style} | "
              f"Best Time: {self.personal_best_time if self.personal_best_time else 'N/A'}")

    def __str__(self):
        return (
            f"Swimmer: {self.name}, {self.age}, {self.stroke_style}, "
            f"{self.country or ''}, {self.salary if self.salary is not None else ''}, "
            f"{self.personal_best_time if self.personal_best_time is not None else ''}"
        )

    @staticmethod
    def parse(line):
        parts = line.strip().split(":")[1].split(",")
        while len(parts) < 6:
            parts.append(None)
        return Swimmer(*[p.strip() if p else None for p in parts])
