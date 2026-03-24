# while loop
# initialization step
num = 1000
while num > 0:
    if num == 800:
        break
    print(num)     
    # increment step 
    num  = num - 50
    
word = 'python'

 
while True:
    guess = str(input('which is the most popular programming language in 2026?....\n'))
    if guess == '':
        print('please enter a  valid guess')
        continue
    if guess == word:
        print('congratulation, you guessed right!') 
        break
    print('Nice attempt please try another time')

     

while True:
    guess = str(input('Give me a prime number between 1 and 10'))
    if guess == 1:
        print('please enter a valid guess')
        continue
    if guess =='':
        continue
    if guess == word:
        print('congratulations, you guessed right!')
        break
    print('Nice attempt please try another time')

my_num = 7
while True:
    guess = int(input('Give me a prime number between 1 and 10')) # 1
    if guess < 0:
        print('Enter a positive number')
        continue
    if guess == my_num:
        print('Congratulations you made it!')
        break
        print('please try again')

word = 'Algeria'


while True:
    guess = str(input('Name the largest country in Africa')) 
    if guess == '':
        print('Nice attempt,please try another time')
        continue
    if guess == word:
        print('Congratulations you made it')
        break
        print('please try another time')

        

