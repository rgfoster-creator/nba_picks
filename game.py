import pandas as pd
import random

def get_top_picks():
    df = pd.read_csv("nba_number_one_picks.csv")

    top_picks = {}

    for x, row in df.iterrows():
        #goes row by row
        year = int(row['draft_year'])
        player = row['player_name']
        top_picks[year] = player
    return top_picks
    
top_picks = get_top_picks()

def tries():
    attempt = 0
    points = 0
    correct = 0
    wrong = 0
    used_year = []

    while attempt < 3:
        new_year = random.randint(1990, 2021)
    

        while new_year in used_year:
            new_year = random.randint(1990, 2021)
        used_year.append(new_year)
                
        guess = input(f'Who was the top pick in {new_year}? ')
        attempt += 1
        
        if guess.lower() == top_picks[new_year].lower():
            print('You were right!')
            points += 10
            correct += 1
        else:
            print(f'Wrong! It was {top_picks[new_year]}')
            points -= 5
            wrong += 1

    print(f'Correct: {correct}, Wrong: {wrong}')
    return points, correct, wrong

points, correct, wrong = tries()           

with open('top_picks.txt', 'w') as file_variable:
    file_variable.write(f"Score from this run: Correct: {correct}, Wrong:{wrong}\n")

print('Stats')
with open('top_picks.txt', 'r') as file_variable:
    for line in file_variable:
        print(line.strip())

# Write each player to the file and make sure the
# next one goes on a new line.