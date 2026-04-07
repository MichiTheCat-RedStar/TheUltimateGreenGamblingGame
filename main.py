from random import randint


# Загрузка
try: # Проверка или создание файла SAVE
    with open('SAVE', 'a') as f:
        f.close()
except:
    raise ValueError('Ошибка чтения/создания файла сохранения.')

try: # Чтение из SAVE данных
    with open('SAVE', 'r') as f:
        textf = f.read()
        textf = textf.split(';')
        Money = {
        '▲': textf[0],
        '⏶': textf[1],
        '△': textf[2],
        '⟁': textf[3],
        '∆': textf[4] }
        del textf
except:
    Money = {
        '▲': 0,
        '⏶': 0,
        '△': 0,
        '⟁': 0,
        '∆': 0 }


Money = { # DEBUG
        '▲': 1000,
        '⏶': 1000,
        '△': 1000,
        '⟁': 1000,
        '∆': 1000 }


# Функции
def Save():
    try: # Запись  переменных в SAVE
        with open('SAVE', 'w') as f:
            f.write(f"{Money['▲']};{Money['⏶']};{Money['△']};{Money['⟁']};{Money['∆']}")
    except:
        raise ValueError('Ошибка записи SAVE.')

def Currency(MoneyIn:str, MoneyOut:str, Ratio:int):
    global Money
    print(f'\nВы хотите поменять {MoneyIn} на {MoneyOut}...')
    # ConversionIn - Сколько требуется валюты для перевода
    # ConversionOut - Сколько валюты будет выдано после перевода
    if Ratio >= 0:
        ConversionIn = Ratio
        ConversionOut = 1
    else:
        ConversionIn = 1
        ConversionOut = Ratio * -1
    if int(Money[MoneyIn]) < ConversionIn:
        print('У Вас не хватает средст для этого!')
    else:
        print(f'\nУ Вас {Money[MoneyIn]}{MoneyIn} и {Money[MoneyOut]}{MoneyOut}...')
        print(f'Перевод по: {ConversionIn}{MoneyIn} -> {ConversionOut}{MoneyOut}...')
        while True:
            print('Сколько вы хотите перевести?')
            UserInput = input('\nВыберите перевод\\Выберите сумму> ').strip()
            if UserInput == '':
                continue
            else:
                try:
                    UserInput = int(UserInput)
                except ValueError:
                    print(f'"{UserInput}" не является вариантом выбора.')
                    continue
                if UserInput < 0:
                    print('Число не должно быть отрицательным!')
                ConversionIn = UserInput * ConversionIn
                ConversionOut = UserInput * ConversionOut
                if Money[MoneyIn] < ConversionIn:
                    print('У Вас не хватает средст для этого!')
                else:
                    Money[MoneyIn] -= ConversionIn
                    Money[MoneyOut] += ConversionOut
                    print('Перевод успешно совершён!')
            break

def Cash(Money:tuple[str, int]) -> tuple[str, int]:
    # Money:tuple[str, int] - (ключ_валюты, сколько_тратится)
    # Возвращает -> (ключ_валюты, сколько_получит)
    pass    # TODO: суть в функции в том, чтобы быть перед играми, для валидации суммы, чтобы ручками каждый раз не проверять достаточно ли у игрока денег по его ставке и сколько он ставит всего


# Функции-Игры
def Roulette():
    pass


# Основная игра
print('Добро пожаловать в The Ultimate Green Gambling Game!')
while True:
    print('''\nВыберите действи:
1. Играть.
2. Перевести Валюту.
3. Сохранить.
4. Выйти.''')
    UserInput = input('\n> ').strip()
    if UserInput == '1':

        while True: # Выбор игры
            print('''\nВыберите игру:
0. Вернуться.
1. Рулетка.
2. NULL''')
            UserInput = input('\nВыбор игры> ').strip()
            if UserInput == '0':
                break
            elif UserInput == '':
                continue
            elif UserInput == '1':
                Roulette()
            else:
                print(f'"{UserInput}" не является вариантом выбора.')
            
    elif UserInput == '3':
        Save()
        print('\nИгра сохранена!')
    elif UserInput == '2':

        while True: # Перевод валют
            print(f'''\nВыберите какие валюты перевести:
1. Вернуться.
2. (▲ -> ⏶) 100 к 1 ({Money['▲']}▲|{Money['⏶']}⏶)
3. (⏶ -> △) 1000 к 1 ({Money['⏶']}⏶|{Money['△']}△)
4. (△ -> ⟁) 10 к 1 ({Money['△']}△|{Money['⟁']}⟁)
5. (⟁ -> ∆) 42 к 1 ({Money['⟁']}⟁|{Money['∆']}∆)
6. (▲ <- ⏶) 1 к 100 ({Money['▲']}▲|{Money['⏶']}⏶)
7. (⏶ <- △) 1 к 1000 ({Money['⏶']}⏶|{Money['△']}△)
8. (△ <- ⟁) 1 к 10 ({Money['△']}△|{Money['⟁']}⟁)
9. (⟁ <- ∆) 1 к 42 ({Money['⟁']}⟁|{Money['∆']}∆)
0. (Раздать деньги бедным) всё * 0 ({Money['▲']}▲|{Money['⏶']}⏶|{Money['△']}△|{Money['⟁']}⟁|{Money['∆']}∆)''')
            UserInput = input('\nВыберите перевод: ').strip()
            if UserInput == '1':
                pass
            elif UserInput == '2':
                Currency('▲', '⏶', 100)
            elif UserInput == '3':
                Currency('⏶', '△', 1000)
            elif UserInput == '4':
                Currency('△', '⟁', 10)
            elif UserInput == '5':
                Currency('⟁', '∆', 42)
            elif UserInput == '6':
                Currency('⏶', '▲', -100)
            elif UserInput == '7':
                Currency('△', '⏶', -1000)
            elif UserInput == '8':
                Currency('⟁', '△', -10)
            elif UserInput == '9':
                Currency('∆', '⟁', -42)
            elif UserInput == '0':
                if Money == {'▲': 0, '⏶': 0, '△': 0, '⟁': 0, '∆': 0 }:
                    print('Да вы и сами то нищий!')
                else:
                    Money = {'▲': 0, '⏶': 0, '△': 0, '⟁': 0, '∆': 0 }
                    print('Вы раздали деньги бедным! Эх...')
            elif UserInput == '':
                continue
            else:
                print(f'"{UserInput}" не является вариантом выбора.')
                continue
            break

    elif UserInput == '4':
        print('\nУдачи! До встречи!')
        break
    elif UserInput == '':
        continue
    else:
        print(f'"{UserInput}" не является вариантом выбора.')
    print()
Save()