import random

lst_len = random.randint(3, 10)
lst = [random.randint(1, 10) for _ in range(lst_len)]

result_lst = [lst[0], lst[2], lst[-2]]

print('Початковий список: ', lst)
print('Кінцевий список: ', result_lst)

