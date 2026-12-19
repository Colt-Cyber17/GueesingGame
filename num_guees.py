import random
count = 0
while True:
    choice = random.choice(range(1,6)) #1 through 5
    count += 1 #tracks attemps it took to guees
    num = int(input('Enter a number to guees (1-5): '))
    if choice == num:
        print(f'Success you gueesed the number!')
        print(f'Attempts = {count}')
        break
    elif num > 5 or num < 1:
        print('Error that number is too high or its too low')
    else:
        print(f'failed your number was {choice}')

        