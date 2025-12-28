I chose to develop this program in Python due to its clean and easy syntax and its familiar built-in json library. The initial step involves populating a teams list by iterating through the keys of the JSON dataset and sorting them alphabetically to ensure a consistent table layout in the case the data given was not already sorted. The header row is then created by appending each team name to a string starting with "TM," using pythons built in white space syntax to provide consistent padding.

Each subsequent row is built sequentially by implementing a nested loop that iterates through the sorted list twice, treating the teams as both rows (Team A) and columns (Team B). Within this loop, the script accesses the win-loss records through a hashmap structure derived from the JSON data. In cases where Team A and Team B are identical, '--' was used instead, otherwise, the script retrieves and appends the specific win count for that matchup, defaulting to zero in the case that team does not exist in the hashmap. Each row is printed after the row string is complete.

Run "python3 solution.py" to execute the script.

Also I added a test data.json file to ensure I that my formatting was correct to the example.
