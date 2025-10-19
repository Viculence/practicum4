print('Здравствуйте! Как Вас зовут?')
name = input()

print(f'Очень приятно, {name}! Меня зовут Марк.')
print()

print('Сколько Вам лет?')
age = int(input())

Mark_age = 82

if age < Mark_age:
    print(f'Да, {name}, я старше Вас на {Mark_age - age} лет.')
else:
    print(f'Да, {name}, Вы старше меня на {age - Mark_age} лет.')
print()

print('Вам нравиться программировать?')
answer = input().lower()

if answer == 'да':
    print('Превосходно! Уверен, у Вас получится написать множество полезных и хороших программ.')
else:
    print('Жаль. Я думал, Вы сможете написать интересную программу для меня.')

