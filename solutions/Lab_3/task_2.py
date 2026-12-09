def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

def prime(number):
    if number <= 1:
        return False

    num = 2
    while num*num <= number:
        if number % num == 0:
            return False
        num += 1
    return True

def linear_search_count(numbers, target):
    comparisons = 0

    for i in range(len(numbers)):
        comparisons += 1

        if numbers[i] == target:
            return i, comparisons

    return -1, comparisons


def binary_search_count(numbers, target):
    left = 0
    right = len(numbers) - 1
    comparisons = 0

    while left <= right:
        middle = (left + right) // 2

        comparisons += 1
        if numbers[middle] == target:
            return middle, comparisons

        comparisons += 1
        if target < numbers[middle]:
            right = middle - 1
        else:
            left = middle + 1

    return -1, comparisons

def selection_sort(numbers):
    for i in range(len(numbers)):
        min_index = i

        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[min_index]:
                min_index = j

        numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

    return numbers



measurements = [12, 15, 11, 18, 18, 9, 21, 15, 7, 18]

summ = 0
minn = measurements[0]
maxx = measurements[0]
count = 0


for measurement in measurements:
    summ+=measurement
    if measurement<minn:
        minn = measurement
    if measurement>maxx:
        maxx = measurement
    if measurement%2==0:
        count+=1

averege = summ/len(measurements)
averege_count = 0
for measurement in measurements:
    if measurement>averege:
        averege_count+=1

print('Сумма:', summ)
print('Минимум:', minn)
print('Максимум:', maxx)
print('Количество чётных:', count)
print('Среднее арифметическое:', averege)
print('Количество значений выше среднего:', averege_count)

target = int(input('Введите число для поиска'))
print('Индекс первого вхождения:', linear_search(measurements, target))
number = int(input('Введите число для проверки на простоту'))

if prime(number):
    print('Число простое')
else:
    print('Число составное или не относится к положительным простым числам')

with open('input_task2_10.txt') as f:
    numbers = list(map(int, f.readline().split()))
    numbers = selection_sort(numbers)
    target = numbers[-1]
    print(binary_search_count(numbers, target))
    print(linear_search_count(numbers, target))