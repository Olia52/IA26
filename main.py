print ('Угадай число')
import random
number = random.randint (1, 100)
attempts = 0
while True:
    guess = int(input('Введите число'))
    attempts += 1
    if guess < number:
        print ('число мало. Введите новое') 
    elif guess > number:
        print ('число большое. Введите новое') 
    else:
        print (f'Вы угадали за {attempts} попыток')
        break