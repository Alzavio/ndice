from random import randrange
import numpy as Numpy

# M number of N sided dice
def roll(m, n):
    total = 0
    for i in range(m):
        rolled = randrange(1, n+1)
        print("Rolled:", rolled)
        total += rolled
    return total

# M number of N sided dice K times
def multiple_dice_roll(m, n, k):
    total = 0
    for i in range(m * k):
        rolled = randrange(1, n+1)
        print("Rolled:", rolled)
        total += rolled
    return total


def probability(m, n):
    result_probability = []
    depth = m

    def findSum(result_probability, depth, n, value=0):
        print('ran')
        if depth == 0:
            # find existing dict with this key and increment, otherwise append new dict
            for d in result_probability:
                if value in d:
                    d[value] += 1
                    break
            else:
                result_probability.append({value: 1})
            return

        for i in range(n):
            i += 1
            print('ran subprocess', value + i, 0)
            findSum(result_probability, depth - 1, n, value + i)

    findSum(result_probability, depth, n, 0)
    print(result_probability)

    # Get the total number of possible sums (non distinct)
    total = 0
    for d in result_probability:
        total += list(d.values())[0]

    print('Total', total)
    for d in result_probability:
        key = list(d.keys())[0]
        d[key] = d[key] / total

    print(result_probability)

selection = input("Enter \n 1. To run one die \n 2. Find probability distribution \n 3. To run multiple dice\n\n> ")
try:
    m = int(input("Enter number of dice: "))
    n = int(input("Enter number of sides: "))

    if selection == "1":
        print("\n", roll(m, n))
    elif selection == "2":
        print("\n", probability(m, n))
    elif selection == "3":
        print(multiple_dice_roll(m, n, int(input("Enter number of times to roll: "))))
    else:
        print("Invalid selection")
except ValueError:
    print("Invalid side, number of dice or number of times to roll. Please enter only integers.")