
from utils import (
    load_athletes_from_file,
    save_athletes_to_file,
    get_athlete_stats,
    find_athlete_by_name,
    delete_athlete as delete_by_name,
    plot_athlete_distribution,
    plot_salary_distribution,
    plot_endorsement_distribution
)

athletes = []
filename = None
unsaved = False

def load_file():
    global athletes, filename, unsaved
    fn = input("Enter filename: ").strip()
    new_list = load_athletes_from_file(fn)
    if new_list:
        athletes = new_list
        filename = fn
        unsaved = False
    else:
        print("No athletes loaded.")

def print_stats():
    stats = get_athlete_stats(athletes)
    print("\n===== Athlete Statistics =====")
    print("---------------------------------")
    print(f"{stats['total']} athletes")
    print(f"{stats['hockey']} Hockey Players")
    print(f"{stats['ball_players']} Ball Players "
          f"({stats['basketball']} Basketball & {stats['football']} Football)")
    print(f"{stats['swimmer']} Swimmers")
    print("\nEndorsements:")
    print("---------------------------------")
    for brand, count in sorted(stats['endorsements'].items()):
        print(f"{brand} ({count})")
    print("\nGoals scored:")
    print("---------------------------------")
    for goals, name in stats['goals']:
        print(f"{goals} {name}")
    print("\nTouchdowns:")
    print("---------------------------------")
    for td, name in stats['touchdowns']:
        print(f"{td} {name}")

def delete_athlete():
    global unsaved
    name = input("Enter the name of the athlete: ").strip()
    if delete_by_name(athletes, name):
        print(f"Deleted all athletes named '{name}'.")
        unsaved = True
    else:
        print(f"No athlete found with name '{name}'.")

def save_file():
    global unsaved
    if not filename:
        print("No file loaded. Load a file first.")
        return
    if save_athletes_to_file(filename, athletes):
        print(f"Saved {len(athletes)} athlete(s) to '{filename}'.")
        unsaved = False
    else:
        print("Save failed.")

def athlete_info():
    name = input("Enter athlete's name: ").strip()
    matches = find_athlete_by_name(athletes, name)
    if not matches:
        print(f"No athlete found with name '{name}'.")
        return
    print(f"\nFound {len(matches)} match(es):")
    for a in matches:
        a.printStats()
        a.printEndorsement()
        print("---")

def display_chart():
    while True:
        print("""
--- Display Chart ---
1. Number of Athletes (Level 1)
2. Number of Athletes (Leaf Level)
3. Average Salaries (Level 1)
4. Average Salaries (Leaf Level)
5. Endorsements Distribution
6. Return to Main Menu
""")
        choice = input("Select (1-6): ").strip()
        if choice == '1':
            plot_athlete_distribution(athletes, level='level1')
        elif choice == '2':
            plot_athlete_distribution(athletes, level='leaf')
        elif choice == '3':
            plot_salary_distribution(athletes, level='level1')
        elif choice == '4':
            plot_salary_distribution(athletes, level='leaf')
        elif choice == '5':
            plot_endorsement_distribution(athletes)
        elif choice == '6':
            break
        else:
            print("Invalid selection. Please choose 1–6.")

def main_menu():
    while True:
        print("""
===== Athlete Database Menu =====
1. Load File
2. Print Stats
3. Delete Athlete
4. Save File
5. Athlete Info
6. Display Chart
7. Exit
""")
        choice = input("Select an option (1-7): ").strip()
        if choice == '1':
            load_file()
        elif choice == '2':
            print_stats()
        elif choice == '3':
            delete_athlete()
        elif choice == '4':
            save_file()
        elif choice == '5':
            athlete_info()
        elif choice == '6':
            display_chart()
        elif choice == '7':
            if unsaved and input("You have unsaved changes. Exit without saving? (yes/no): ").strip().lower() != 'yes':
                print("Exit cancelled.")
                continue
            print("Exiting Athletes Database.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

if __name__ == "__main__":
    main_menu()
