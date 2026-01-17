import collections

Card = collections.namedtuple('Card', ['rank', 'suit'])


class FrenchDeck:
    # VAO: note the 3 different ways of creating a list
    # list comprehension + concatenation with list () + .split() on str
    # also, both are class variables, not instance-level
    ranks = [str(n) for n in range(2, 11)] + list('JQKA')
    suits = 'spades diamonds clubs hearts'.split()

    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, position):
        return self._cards[position]


## named tuple, useful to represent a bundle of attributes with no custom methods
# FrenchDesk() is a class composed of named tuples
beer_card = Card('7', 'diamonds')
## the advantages of using special methods (dunder) in Python
# you can use built-in functions and standard library over your data structure
# e.g., deck is iterable, sliceable, sortable etc. because of the special methods
deck = FrenchDeck()
print(len(deck))
from random import choice

print(choice(deck))
print(deck[3], deck[12::13])
for card in deck:
    print(card)
for card in reversed(deck):
    print(card)
print(Card('Q', 'hearts') in deck, Card('10', 'beasts') in deck)
# sorting based on key
suit_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)
print(len(suit_values))


def spades_high(card):
    # rank_value = index position of each rank (2 = 0 | 3 = 1 ... | A = 12)
    rank_value = FrenchDeck.ranks.index(card.rank)
    # index position of rank * 4 + 3 | 2 | 1 | 0
    # A spades =  12 * 4 + 3 = 51, topmost index; 2 clubs = 0 * 4 + 0 = 0 first index
    return rank_value * len(suit_values) + suit_values[card.suit]


# you can pass a function as key; return is the changed index per spades_high's return
for card in sorted(deck, key=spades_high):
    print(card)
