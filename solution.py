import json

def main():
    data = json.load(open("data.json", "r"))

    teams = []
    for team in data.keys():
        teams.append(team)
    teams.sort()

    width = 6

    # pad with width for formatting
    header = f"{'TM':<{width}}"
    for team in teams:
        header += f"{team:>{width}}"
    
    print(header)
    print("-" * len(header))

    for team_a in teams:
        # build each row, starting with team name
        row_str = f"{team_a:<{width}}"
        
        for team_b in teams:
            # in the case of same team, put --
            if team_a == team_b:
                val = "--"
            else:
                # get win-loss record against the team, if existing, else 0-0
                record = data.get(team_a, {}).get(team_b, {'W': 0, 'L': 0})
                # extract only wins
                val = f"{record['W']}"
            
            # append to the row string with correct padding
            row_str += f"{val:>{width}}"
        
        print(row_str)

    print("-" * len(header))
    print(header)

if __name__ == "__main__":
    main()