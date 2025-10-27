"""
game will be played for 10 rounds
Rock + paper -> Rock
Rock + Scissor -> Rock
Scissor + Paper -> Scissor
Same - Samr -> Tie

Rock = 0
Paper = 1
Scissor = 2
"""

import random

choices = ['rock', 'paper', 'scissor']
user_score = 0
program_score = 0

print("welcome to rock, paper, scissor game")
print("game will be played for 10 rounds")
input("press enter to start")

for i in range(10):
    print(f"\nround {1+i} of 10")
    user_choice = input("Rock, Paper, Scissor?  ").lower()
    program_choice = choices[random.randint(0,2)]

    if user_choice == program_choice:
        print("Tie")
    else:
        if user_choice == 'rock':
            if program_choice == 'paper':
                program_score += 1
                print("program wins this round")
            elif program_choice == 'scissor':
                user_score += 1
                print("you win this round")
        elif user_choice == 'paper':
            if program_choice == 'scissor':
                program_score += 1
                print("program wins this round")
            elif program_choice == 'rock':
                user_score += 1
                print("you win this round")
        elif user_choice == 'scissor':
            if program_choice == 'rock':
                program_score += 1
                print("program wins this round")
            elif program_choice == 'paper':
                user_score += 1
                print("you win this round")

if user_score > program_score:
    print("you win this round")
elif user_score < program_score:
    print("you lose this round")
else:
    print("its a tie overall")






