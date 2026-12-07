

print('Hello Welcome to the random number guessing game')
print('Im thinking of a number between 1 and 100.')
print('you have a few chances to get it right')
print(' ')
print(' ')

again ='y'

while again == y:
    print('Please select the difficulty')
    print('1. easy (10 chances)')
    print('2. medium (5 chances)')
    print('3. Hard (3 Chances)')

    x = random.randint(1,100)
    diffy = int(input('Enter your choice:'))

    if diffy == 1:
        chances = 10
    elif diffy == 2:
        chances == 5
    elif diffy == 3:
        chances == 3


    for y in range(chances + 1):
        guessy = int(input(Enter your guess:))
        if guessy == x:
            print('Congrats you got it correct')
            print('you won!!')
            break
        elif guessy > x:
            print('your guess was too high')
        elif guessy < x:
            print('your guess was too low')

    again = input('would you like to play another round? y = again, anything else = stop')

    











