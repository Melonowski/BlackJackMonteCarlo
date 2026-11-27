import numpy as np
import pandas as pd
import random
import possibleMoves as pm
import strategies as strat
import matplotlib.pyplot as plt

colors = ["diamonds","spades","hearts","clubs"]
values = [2,3,4,5,6,7,8,9,10,"J","Q","K","A"]

games = 100000
num_decks = 6
firstBetAmount = 100
betAmount = float(firstBetAmount)
startingChips = 100000
chips = float(startingChips)

deck = np.array([
    (color,value)
    for i in range(num_decks)
    for color in colors
    for value in values
])

newDeck = deck.copy()

playerCards = []
dealerCards = []
hands = []
everyHandPlayed = []
EV = 0
isInsured = False

insuranceTaken = 0
insuranceProfit = 0
PlayerBust = 0
blackjacks = 0
wins = 0
draws = 0
loses = 0
currentChips = []
outputsY = []
outputsX = ["BlackJacks","Wins","Draws","Loses","PlayerBusts","Loses + PlayerBusts","Wins + BlackJacks","Insurance Taken","Insurance Profit"]

def firstCards():
    global newDeck,chips,insuranceProfit
    index = np.random.randint(len(newDeck))
    playerCards.append(newDeck[index])
    newDeck = np.delete(newDeck,index,axis=0)

    index = np.random.randint(len(newDeck))
    playerCards.append(newDeck[index])
    newDeck = np.delete(newDeck, index, axis=0)

    index = np.random.randint(len(newDeck))
    dealerCards.append(newDeck[index])
    newDeck = np.delete(newDeck, index, axis=0)

    index = np.random.randint(len(newDeck))
    dealerCards.append(newDeck[index])
    newDeck = np.delete(newDeck, index, axis=0)

    hand_index = 0
    while hand_index < len(hands):
        strategy(5, hands[hand_index])
        hand_index += 1
    else:
        if isInsured:
            chips -= betAmount / 2
            if handValue(dealerCards) == 21:
                chips += betAmount * (3/2)
                insuranceProfit += 1

        for hand in hands:
            gettingWinner(hand)

def strategy(choice,playerCards):
    global newDeck,betAmount,isInsured,hands,insuranceTaken
    doubleDown = False
    match choice:
        case 1:
            #StopAtSeventeen
            while not strat.stopAtSeventeen(handValue(playerCards)):
                newDeck = pm.hit(playerCards,newDeck)
            return pm.stop()
        case 2:
            #BasicStrategy
            pass
        case 3:
            #Martingale
            pass
        case 4:
            #CardCounting
            pass
        case 5:
            #RandomStrategy
            while handValue(playerCards) < 21 and not doubleDown:
                temp = strat.randomStrategy(playerCards,dealerCards,newDeck,betAmount,isInsured)
                match temp[0]:
                    case 0:
                        break
                    case 1:
                        newDeck = temp[2]
                    case 2:
                        newDeck = temp[2][0]
                        betAmount = temp[2][1]
                        doubleDown = True
                        break
                    case 3:
                        hands = temp[2][0]
                        newDeck = temp[2][1]
                if temp[1]:
                    isInsured = True
                    insuranceTaken += 1
            return pm.stop()





def handValue(cards):
    hv = 0
    aces = 0
    for card in cards:
        if card[1] == "J" or card[1] == "Q" or card[1] == "K":
            hv += 10
        elif card[1] == "A":
            aces += 1
        else:
            hv += int(card[1])

    hv += 11 * aces
    for A in range(aces):
        if hv > 21:
            hv -= 10

    return hv


def gettingWinner(playerCards):
    global chips
    global newDeck
    global wins,draws,loses,blackjacks,PlayerBust,insuranceProfit,insuranceTaken

    if handValue(playerCards) == 21 and len(playerCards) == 2:
        if handValue(dealerCards) == 21:
            draws += 1
        else:
            chips += betAmount * (3/2)
            blackjacks += 1
        return

    if handValue(playerCards) > 21:
        chips -= betAmount
        PlayerBust += 1
        return

    while handValue(dealerCards) < 17 :
        index = np.random.randint(len(newDeck))
        dealerCards.append(newDeck[index])
        newDeck = np.delete(newDeck, index, axis=0)

    if handValue(playerCards) > handValue(dealerCards) or handValue(dealerCards) > 21:
        chips += betAmount
        wins += 1
    elif handValue(playerCards) < handValue(dealerCards):
        chips -= betAmount
        loses += 1
    else:
        draws += 1

def playGame():
    global playerCards
    global dealerCards
    global newDeck
    global hands
    global betAmount
    global isInsured
    global everyHandPlayed

    #betAmount = firstBetAmount
    currentChips.append(chips)
    playerCards = []
    dealerCards = []
    hands = [playerCards]
    everyHandPlayed = []
    isInsured = False
    betAmount = firstBetAmount

    if len(newDeck) < 0.2 * len(deck):
        newDeck = deck.copy()


    firstCards()




if __name__ == "__main__":
    gamesCounter = 0
    x0 = 0
    for i in range(games):
        playGame()
        gamesCounter+= 1
        if chips <= 0 and x0 == 0:
            x0 = i
        if chips < -5000000 or chips > 5000000:
            break

    EV = (chips-startingChips)/(games * betAmount)
    if True:
        #placeholder

        plt.figure(1)
        plt.plot(range(gamesCounter),currentChips,label = f"House Edge is {-EV * 100:.2f}%")
        plt.xlabel("Number of Games")
        plt.ylabel("Current Chips")
        plt.title("Stop At 17 Strategy")
        plt.axhline(y = 0, linestyle = "--",color = "red",label = "0 chips mark")
        if x0 > 0:
            plt.axvline(x = x0, linestyle = "--",color = "blue",label = f"Bankruptcy Point reached after {x0} games")
        plt.legend()

    plt.figure(2)
    outputsY = [blackjacks,wins,draws,loses,PlayerBust,loses+PlayerBust,wins+blackjacks,insuranceTaken,insuranceProfit]
    plt.bar_label(plt.bar(outputsX, outputsY, color = ["gold","green","gray","red","black","#5f0202","blue","cyan","cyan"]),fmt='%.0f', padding=3)

    plt.show()



