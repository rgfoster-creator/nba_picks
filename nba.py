import random

def get_top_picks():
    year = 2004
    top_picks = {}
    
    for i in range(21):
        year += 1
        top_pick = input(f'Enter the #1 NBA pick in {year}: ')
        top_picks[year] = top_pick
    return top_picks

top_picks = get_top_picks()

def tries():
    attempt = 0
    points = 0
    used_year = []

    while attempt < 3:
        new_year = random.randint(2005, 2025)
    

        while new_year in used_year:
            new_year = random.randint(2005, 2025)
            
        used_year.append(new_year)
                
        guess = input(f'Who was the top pick in {new_year}? ')
        attempt += 1
        
        if guess.lower() == top_picks[new_year].lower():
            print('You were right!')
            points += 10
        else:
            print(f'Wrong O! It was {top_picks[new_year]}')
            points -= 5

        print(f'You have {points} points.')
       
        
    return points
    points = tries()               
 #run the game, and when its over, save the final score in points

with open('top_picks.txt', 'a') as file_variable:
    file_variable.write(f"---- Picks from this run ------ \n")
    for year, player in top_picks.items():        
        file_variable.write(f'{year}: {player}\n')

# Write each player to the file and make sure the
# next one goes on a new line.

print('\n All of the saved picks so far: ')
with open('top_picks.txt', 'r') as file_variable:
    for line in file_variable:
        print(line.strip())