import random
from visuals import logo
from values import suits, ranks, card_values

print(logo)

def create_deck(deck):
    for suit in suits:
        for rank in ranks:
            deck.append(f"{rank} of {suit}")
    random.shuffle(deck)
    return deck

def deal_card(deck):
    return deck.pop()

def calculate_score(hand):
    score = 0; aces = 0
    for card in hand:
        rank = card.split()[0]
        score += card_values[rank]
        if rank == "A":
            aces += 1
    while score > 21 and aces > 0:
        score -= 10
        aces -= 1
    return score

def play():
    deck = create_deck([])
    player_hand = []
    dealer_hand = []
    for _ in range(2):
        player_hand.append(deal_card(deck))
        dealer_hand.append(deal_card(deck))
    game_over = False
    while not game_over:
        player_score = calculate_score(player_hand)
        print(f"Your cards: {player_hand}, current score: {player_score}")
        print(f"Dealer's first card: {dealer_hand[0]}")
        if player_score > 21:
            game_over = True
        else:
            hit = input("Type 'y' to get another card, type 'n' to pass: ")
            if hit == "y":
                player_hand.append(deal_card(deck))
            else:
                game_over = True
    player_score = calculate_score(player_hand)
    while calculate_score(dealer_hand) < 17:
        dealer_hand.append(deal_card(deck))
    dealer_score = calculate_score(dealer_hand)
    print(f"Your final hand: {player_hand}, final score: {player_score}")
    print(f"Dealer's final hand: {dealer_hand}, final score: {dealer_score}")
    if player_score > 21:
        print("You went over. You lose 😭")
    elif dealer_score > 21:
        print("Dealer went over. You win! 😁")
    elif player_score > dealer_score:
        print("You win! 😁")
    elif player_score < dealer_score:
        print("You lose 😤")
    else:
        print("It's a draw 🙃")

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    play()
    print(logo)