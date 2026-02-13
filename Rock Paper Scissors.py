import random
from collections import Counter
from colorama import init, Fore, Style

init(autoreset=True)

CHOICES = ["rock", "paper", "scissors"]
BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

def colored(text, color=Fore.YELLOW):
    return color + str(text) + Style.RESET_ALL

def get_player_choice():
    prompt = Fore.GREEN + "Choose (rock/paper/scissors) or 'quit' to exit: "
    while True:
        choice = input(prompt).strip().lower()
        if choice == "quit":
            return "quit"
        if choice in CHOICES:
            return choice
        print(Fore.RED + "Invalid choice. Please type rock, paper, or scissors.")

def ai_choice(player_history):
    # Simple frequency-based AI: bias toward beating player's most common move
    if not player_history:
        return random.choice(CHOICES)
    counts = Counter(player_history)
    most_common_player_move, _ = counts.most_common(1)[0]
    # AI should pick the move that beats the player's most common move
    for move, beats in BEATS.items():
        if beats == most_common_player_move:
            return move
    return random.choice(CHOICES)

def determine_winner(player, ai):
    if player == ai:
        return "tie"
    if BEATS[player] == ai:
        return "player"
    return "ai"

def rps_game():
    print(colored("Welcome to Rock Paper Scissors!", Fore.CYAN))
    player_name = input(Fore.GREEN + "Enter your name: ").strip() or "Player"
    scores = {"player": 0, "ai": 0, "ties": 0}
    history = []

    while True:
        player = get_player_choice()
        if player == "quit":
            print(Fore.CYAN + "Goodbye!")
            break

        ai = ai_choice(history)
        history.append(player)

        result = determine_winner(player, ai)
        if result == "player":
            scores["player"] += 1
            outcome_msg = colored(f"{player_name} wins this round!", Fore.GREEN)
        elif result == "ai":
            scores["ai"] += 1
            outcome_msg = colored("AI wins this round!", Fore.RED)
        else:
            scores["ties"] += 1
            outcome_msg = colored("This round is a tie.", Fore.YELLOW)

        print()
        print(f"You chose: {colored(player, Fore.MAGENTA)}   AI chose: {colored(ai, Fore.BLUE)}")
        print(outcome_msg)
        print(f"Score -> {player_name}: {scores['player']}  AI: {scores['ai']}  Ties: {scores['ties']}")
        print()

        again = input(Fore.GREEN + "Play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print(Fore.CYAN + "Thanks for playing!")
            break

if __name__ == "__main__":
    rps_game()