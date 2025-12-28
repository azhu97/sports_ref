import json

def main():
    data = json.load(open("data.json", "r"))

    teams = []
    for team in data.keys():
        teams.append(team)
    teams.sort()

    width = 6

    # 3. Create the Header Row
    header = f"{'TM':<{width}}"
    for team in teams:
        header += f"{team:>{width}}"
    
    print(header)
    print("-" * len(header))

    # 4. Generate each row
    for team_a in teams:
        # Start row with the Team Name
        row_str = f"{team_a:<{width}}"
        
        for team_b in teams:
            if team_a == team_b:
                # Diagonal: Team vs itself
                val = "--"
            else:
                # Get record, default to 0-0 if missing
                record = data.get(team_a, {}).get(team_b, {'W': 0, 'L': 0})
                val = f"{record['W']}"
            
            row_str += f"{val:>{width}}"
        
        print(row_str)

    print("-" * len(header))
    print(header)

if __name__ == "__main__":
    main()