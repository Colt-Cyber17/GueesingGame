def n():
	print('\n')
n()
import random
while True:
	guees = int(input('Enter a number 1-5: '))
	n()
	num = random.randint(1,5)
	if guees > 5 or guees <= 0:
		print('Error you cant enter that number, pick 1-5: ')
		break 
	elif guees == num:
		print('------------------------------------')
		print('Nice job you got the right number!')
		print('------------------------------------')
		break
	else:
		print(f'Your guees is {guees} your number is {num}')
		
