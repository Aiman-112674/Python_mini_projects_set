import random
import time


moves = ["rock","paper","scissors"]
taunts_win = ["😎  I'm Unstoppable!","🧠  I outsmarted you!","🎯  Easy win!"]
taunts_lose = ["😤  Lucky shot!","😵  You got me this time!","🙄 Beginners luck"]

def get_computer_choice():
    return random.choice(moves)

def decide_winner(player,computer):
    if player==computer:
        return "tie"
    elif(player=="rock" and computer=="scissors") or (player=="paper" and computer=="rock") or(player=="scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"
    
def play_round():
    while True:
        player_choice = input("🪨  Rock, 📄  Paper or ✂️  Scissors? ").lower()
        if player_choice in moves:
            break
        print(" Invalid choice! Please choose rock, paper, or scissors.")
    computer_choice = get_computer_choice()
    print("🤖 Thinking ..." , end="")
    time.sleep(1)
    print(f"I choose: {computer_choice.capitalize()}")

    result = decide_winner(player_choice,computer_choice)
    return result,player_choice,computer_choice

def game():
    print("🎮  Welcome to Rock,Paper,Scissors!")
    rounds_to_win = 2
    player_score = 0
    computer_score = 0
    round_number = 1

    while player_score < rounds_to_win and computer_score < rounds_to_win:
        print(f"\n  Round {round_number} - First to {rounds_to_win} wins!")
        result,player,computer =play_round()
        if result== "player":
           print(f"✅  You win this round!{player.capitalize()} beats {computer} ")
           print("🤖", random.choice(taunts_lose))
           player_score+= 1
        elif result=="computer":
           print(f"❌ You lose this round. {computer.capitalize()} beats {player}")
           print("🤖", random.choice(taunts_win))
           computer_score +=1
        else:
           print(" 🤝 It's a tie!")
    
        print(f"📊 Score-You: {player_score} | Computer: {computer_score}")
        round_number +=1
    

        if player_score > computer_score:
            print("\n 🏆 You won the game! Respect! 🙌")
        else:
             print("\n 💀 I win the game ! Better luck next time!")
    
    replay = input("\n🔁  Wanna play again? (yes/no): ").lower()
    if replay=="yes":
            game()
    else:
           print(" 👋 Thanks for playing ! See you soon.")
game()
