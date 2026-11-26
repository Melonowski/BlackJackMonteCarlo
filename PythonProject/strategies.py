import possibleMoves as pm
import numpy as np

def stopAtSeventeen(playerHandV):
    if playerHandV >= 17:
        return True
    elif playerHandV < 17:
        return False

def basicStrategy():
    pass

def martingale():
    pass

def cardCounting():
    pass

def randomStrategy(playerCards,dealerCards,newDeck,betAmount,insurance):

    if dealerCards[0][1] == 'A' and not insurance:
        n = np.random.randint(2)
        if n == 1:
            insurance = True


    if playerCards[0][1] == playerCards[1][1]:
        num = np.random.randint(4)
    else:
        num = np.random.randint(3)

    match num:
        case 0:
            return 0,insurance,True
        case 1:
            return 1,insurance,pm.hit(playerCards, newDeck)
        case 2:
            return 2,insurance,pm.doubleDown(playerCards, newDeck, betAmount)
        case 3:
            return 3,insurance,pm.split(playerCards, newDeck)
