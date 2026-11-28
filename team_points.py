# problem 3 Team points
def points_by_teams(scores, teams):
    result = {}

    for team, players in teams.items():
        total = 0
        for player in players:
            total += scores[player]
        result[team] = total

    return result

def main():
    scores = {}
    teams = {}
    with open("players.txt") as file:
        for line in file:
            if not line:
                continue

            name, points, team = line.split()
            points = int(points)
            scores[name] = points
            if team not in teams:
                teams[team] = []
            
            teams[team].append(name)
            
    pbt = points_by_teams(scores, teams)
    print(f"Scores:  {scores}")
    print(f"Teams:  {teams}")
    print(f"Points by team:  {pbt}")

if __name__ == "__main__":
    main()