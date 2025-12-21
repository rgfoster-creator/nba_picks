import pandas as pd
import random

def get_top_picks():

    #Reads csv of #1 NBA picks and returns a dictonary
    #key = draft year, value = player name
    
    df = pd.read_csv("nba_number_one_picks.csv")

    top_picks = {}

    for x, row in df.iterrows():
        year = int(row['draft_year'])    #convert year to int
        player = row['player_name']      #get player name
        top_picks[year] = player         #store both in dictonary
    return top_picks                     #send dictonary back to caller
    
top_picks = get_top_picks()              #run the function and store the result

def tries():

    #Run a mini quiz, user guesses #1 NBA pick for 3 random years
    #Track points, right/wrong answers, avoid repeating years

    attempt = 0
    points = 0
    right = 0
    wrong = 0
    used_year = []

    while attempt < 3:                          #3 chances to guess a player
        new_year = random.randint(1990, 2021)

        while new_year in used_year:                 #avoid repeating the same year
            new_year = random.randint(1990, 2021)
        used_year.append(new_year)
                
        guess = input(f'Who was the top pick in {new_year}? ')
        attempt += 1
        
        if guess.lower() == top_picks[new_year].lower():
            print('You were right!')
            points += 10
            right += 1
        else:
            print(f'Wrong! It was {top_picks[new_year]}')
            points -= 5
            wrong += 1

    print(f'Right: {right}, Wrong: {wrong}')
    return points, right, wrong

points, right, wrong = tries()           


with open('top_picks.txt', 'w') as file_variable:
    file_variable.write(f"Score from this run: Right: {right}, Wrong:{wrong}\n")

print('Score for this run')
with open('top_picks.txt', 'r') as file_variable:
    for line in file_variable:
        print(line.strip())


from draft_visuals import show_chart
show_chart()
