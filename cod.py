#вариант 9
import math
def equation(a,b,c): #основное уравнение
    return a/(c-b)+math.log(a*math.sqrt(b-c))

def firsttest(a,b,c):
    try:
        res=equation(a,b,c) #вызываем основную функцию
        print(res)
        return res
    except ZeroDivisionError: #ошибка при делении на 0
        print ('деление на ноль')
        return 'деление на ноль'
    except TypeError: #ошибка типа данных, в том числе при комплексном числе
        print('ошибка типов данных')
        return 'ошибка типов данных'
    except ValueError: #если минус под корнем или лог от нуля/отрицательного числа
        print ('ошибка в подкорневом/подлогарифмическом выражении')
        return 'ошибка в подкорневом/подлогарифмическом выражении'
    except Exception as exc: #непредвиденные ошибочки
        print (f'неизвестная ошибка {exc}')
        return f'неизвестная ошибка: {exc}'

if __name__=='__main__': 
    print ('ручное тестирование')
    firsttest(2, 5, 1)  #проверка пройдена: c-b = -4, под корнем: 4, под логарифмом, 4.Всё окей
    firsttest(1, 5, 5)  #тестирование ZeroDivisionError (c-b= 0)
    firsttest(1, 2, 4)  #тесирование ValueError (b-c= -2, отрицательное под корнем)
    firsttest(-2, 5, 1) #тестирование ValueError (b-c=4, корень=2, под логарифмом:-4, отрицательное под логарифмом)
    firsttest('2', 5, 1) #тестирование TypeError (строка вместо числа)
    firsttest(complex(2, 3), 5, 1) #тестирование TypeError (math не работает с комплексными)
    print('конец тестирования')


