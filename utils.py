
from typing import List, Dict, Any, Optional
from athlete import Athlete
from hockey import HockeyPlayer
from ball import BasketballPlayer, FootballPlayer, BallPlayer
from swimmer import Swimmer
import matplotlib.pyplot as plt

def load_athletes_from_file(filename: str) -> List[Athlete]:
    athletes = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(':', 1)
                if len(parts) != 2:
                    print(f"Warning: Invalid line format: {line}")
                    continue
                athlete_type, payload = parts[0].strip(), parts[1].strip()
                if athlete_type == "HockeyPlayer":
                    athletes.append(HockeyPlayer.parse(line))
                elif athlete_type == "BasketballPlayer":
                    athletes.append(BasketballPlayer.parse(line))
                elif athlete_type == "FootballPlayer":
                    athletes.append(FootballPlayer.parse(line))
                elif athlete_type == "Swimmer":
                    athletes.append(Swimmer.parse(line))
                else:
                    print(f"Warning: Unknown athlete type: {athlete_type}")
    except FileNotFoundError:
        print(f"Error: File {filename} not found")
    except Exception as e:
        print(f"Error reading file: {e}")
    return athletes

def save_athletes_to_file(filename: str, athletes: List[Athlete]) -> bool:
    try:
        with open(filename, 'w') as file:
            for athlete in athletes:
                if isinstance(athlete, HockeyPlayer):
                    file.write(str(athlete) + '\n')
                elif isinstance(athlete, BasketballPlayer):
                    file.write(str(athlete) + '\n')
                elif isinstance(athlete, FootballPlayer):
                    file.write(str(athlete) + '\n')
                elif isinstance(athlete, Swimmer):
                    file.write(str(athlete) + '\n')
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False

def get_athlete_stats(athletes: List[Athlete]) -> Dict[str, Any]:
    stats: Dict[str, Any] = {
        'total': len(athletes),
        'hockey': len([a for a in athletes if isinstance(a, HockeyPlayer)]),
        'basketball': len([a for a in athletes if isinstance(a, BasketballPlayer)]),
        'football': len([a for a in athletes if isinstance(a, FootballPlayer)]),
        'swimmer': len([a for a in athletes if isinstance(a, Swimmer)]),
        'ball_players': len([a for a in athletes if isinstance(a, BallPlayer)]),
        'endorsements': {},
        'goals': [],
        'touchdowns': []
    }

    for a in athletes:
        if isinstance(a, BallPlayer) and a.endorsement:
            stats['endorsements'][a.endorsement] = stats['endorsements'].get(a.endorsement, 0) + 1

        if isinstance(a, HockeyPlayer):
            stats['goals'].append((a.goals_scored, a.name))

        if isinstance(a, FootballPlayer) and a.touchdowns is not None:
            stats['touchdowns'].append((a.touchdowns, a.name))

    stats['goals'].sort(key=lambda x: (-x[0], x[1]))
    stats['touchdowns'].sort(key=lambda x: (-x[0], x[1]))

    return stats

def find_athlete_by_name(athletes: List[Athlete], name: str) -> List[Athlete]:
    return [a for a in athletes if a.name.lower() == name.lower()]

def delete_athlete(athletes: List[Athlete], name: str) -> bool:
    matches = find_athlete_by_name(athletes, name)
    if not matches:
        return False
    for a in matches:
        athletes.remove(a)
    return True

def plot_athlete_distribution(athletes: List[Athlete], level: str = 'level1') -> None:
    if level == 'level1':
        counts = {
            'HockeyPlayer': sum(isinstance(a, HockeyPlayer) for a in athletes),
            'BallPlayer': sum(isinstance(a, BallPlayer) for a in athletes),
            'Swimmer': sum(isinstance(a, Swimmer) for a in athletes)
        }
    else:
        counts = {
            'HockeyPlayer': sum(isinstance(a, HockeyPlayer) for a in athletes),
            'BasketballPlayer': sum(isinstance(a, BasketballPlayer) for a in athletes),
            'FootballPlayer': sum(isinstance(a, FootballPlayer) for a in athletes),
            'Swimmer': sum(isinstance(a, Swimmer) for a in athletes)
        }
    counts = {k: v for k, v in counts.items() if v > 0}
    plt.figure(figsize=(6, 6))
    plt.pie(counts.values(), labels=counts.keys(), autopct='%1.1f%%')
    plt.title('Athlete Distribution')
    plt.axis('equal')
    plt.show()

def plot_salary_distribution(athletes: List[Athlete], level: str = 'level1') -> None:
    def avg(lst):
        return sum(lst)/len(lst) if lst else 0
    if level == 'level1':
        groups = {
            'HockeyPlayer': [a.salary for a in athletes if isinstance(a, HockeyPlayer) and a.salary is not None],
            'BallPlayer': [a.salary for a in athletes if isinstance(a, BallPlayer) and a.salary is not None],
            'Swimmer':    [a.salary for a in athletes if isinstance(a, Swimmer)    and a.salary is not None]
        }
    else:
        groups = {
            'HockeyPlayer':   [a.salary for a in athletes if isinstance(a, HockeyPlayer)   and a.salary is not None],
            'BasketballPlayer': [a.salary for a in athletes if isinstance(a, BasketballPlayer) and a.salary is not None],
            'FootballPlayer': [a.salary for a in athletes if isinstance(a, FootballPlayer) and a.salary is not None],
            'Swimmer':        [a.salary for a in athletes if isinstance(a, Swimmer)        and a.salary is not None]
        }
    avgs = {k: avg(v) for k, v in groups.items() if v}
    if not avgs:
        print("No salary data available")
        return
    plt.figure(figsize=(6, 6))
    plt.pie(avgs.values(), labels=avgs.keys(), autopct='%1.1f%%')
    plt.title('Average Salary Distribution')
    plt.axis('equal')
    plt.show()

def plot_endorsement_distribution(athletes: List[Athlete]) -> None:
    endorsements: Dict[str,int] = {}
    for a in athletes:
        if isinstance(a, BallPlayer) and a.endorsement:
            endorsements[a.endorsement] = endorsements.get(a.endorsement, 0) + 1
    if not endorsements:
        print("No endorsement data available")
        return
    plt.figure(figsize=(6, 6))
    plt.pie(endorsements.values(), labels=endorsements.keys(), autopct='%1.1f%%')
    plt.title('Endorsement Distribution')
    plt.axis('equal')
    plt.show()

