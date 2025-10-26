# Find the position!


def position(letter):
    letter  = letter.lower()
    alpabet = 'abcdefghijklmnopqrstuvwxyz'

    for i in range(len(alpabet)):
        if letter == alpabet[i]:
            return "Position of alphabet: {}" .format(i+1)

    return 


print(position("a"))
print(position("y"))