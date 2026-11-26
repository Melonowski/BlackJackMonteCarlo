
import numpy as np

def stop():
    return True
    #m.gettingWinner()

def hit(playerCards,newDeck):
    index = np.random.randint(len(newDeck))
    playerCards.append(newDeck[index])
    return np.delete(newDeck, index, axis=0)


def doubleDown(playerCards,newDeck,betAmount):
    return hit(playerCards,newDeck),betAmount*2


def insurance():
    return True

def split(playerCards,newDeck):
    newPlayerCardsOne = [playerCards[0][1]]
    newPlayerCardsTwo = [playerCards[1][1]]
    newDeck = hit(newPlayerCardsOne,newDeck)
    newDeck = hit(newPlayerCardsTwo,newDeck)
    hands = [newPlayerCardsOne,newPlayerCardsTwo]
    return hands,newDeck
