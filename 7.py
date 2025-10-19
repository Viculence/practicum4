scores = input('Введите рекорды Кирилла, Арины и Сергея через пробел: ')

K, A, S = map(int, scores.split())

best_score = K
if A > best_score:
    best_score = A
if S > best_score:
    best_score = S

print(f'Лучший результат: {best_score}')