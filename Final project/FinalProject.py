# В программе Python пользователь загадывает число в выбранном диапазоне чисел. C++ предлагает варианты чисел, Python
# сравнивает их с загаданным числом (больше/меньше/равно). Когда C++ находит загаданное число, Python подтверждает это и цикл
# выполнения программ прерывается, выводистчя загаданное пользователем и отгаданное C++ число.

from ctypes import CDLL

# Загрузка библиотеки C++
lib = CDLL('./guessnumber.dll')
print('Введите начало и конец диапазона числа, которое C++ должен отгадать')
minRange = int(input('Введите начало диапазона: '))
maxRange = int(input('Введите конец диапазона: '))
numberToGuess = int(input('Введите число, которое C++ должен отгадать: '))


def checkResp():      #функция сравнивает предлагаемое C++ число с числом, которое загадал пользователь, выдает 1/-1/0
    global response
    if guess > numberToGuess:
        response = 1
    else:
        if guess == numberToGuess:
            response = 0
        else:
            response = -1
    return response


guess = lib.setRange(minRange, maxRange) #обращение к 1-й функции C++, передает диапазон чисел, назад от C++ получает 1-е число

response = checkResp()                  # роверяет 1-е число, предложенное C++


while response != 0:                    #выполняется тело цикла, пока C++ не угадает число
    guess = lib.guessNumber(response)   #передает C++ результат сравнения загаданного числа с числом, предложенным C++
    response = checkResp()              #проверяет последующие числа, предложенные C++



print("ответ Python - C++, ты молодец, отгадал мое число ", guess)


# g++ -shared -o guessnumber.dll guessnumber.cpp
