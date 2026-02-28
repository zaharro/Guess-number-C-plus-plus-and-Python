
#include <iostream>
#include <cmath>
using namespace std;

extern "C" { // Экспорт 1-й функции, которую мы хотим вызвать из Python
unsigned minRange;
unsigned maxRange;
unsigned guess;
unsigned max0;
int attempt{1};

int setRange(int min, int max) // получаем диапазон чисел для поиска, передаем первое число
  {
    guess = round((min + max) / 2);  //первое число - в середине диапазона
    minRange = min;
    maxRange = max;
    max0 = max;  //для случая, когда загадано последнее число диапазона
    
    cout << attempt << " attempt. C++ suggested number: " << guess << endl; //выводим 1-е число
    return guess;
  }
}
  extern "C" { // Экспорт 2-й функции, которую мы хотим вызвать из Python
  
int guessNumber(int response) // на выходе предлагаемое число, на входе - результат сравнения предыдущего числа с загаданным
  {
    cout << "Python responded with: " << response << endl; //Выводим ответ от Python 
    if (response == 0) return guess;
        else if (response == 1) maxRange = guess; //определяем диапазон поиска
            else minRange = guess;
      
    guess = round((minRange + maxRange) / 2); // обращаемся к середине диапазона поиска
    attempt += 1; // считаем число попыток
    cout << attempt << " attempt. C++ suggested number: " << guess << endl;//выводим последующие числа
    if (attempt > 100) guess = max0; //для случая, когда загадано последнее число диапазона
      return guess; //возвращаем предлагаемое число
    }
}

int main(){


    
}