print('Вы поедете на бал?')

answer = input('Ответ: ')

answer_lower = answer.lower().strip()

if not (answer_lower == 'да' or answer_lower == 'нет'):
    print('Верно')
else:
    print('Неверно')