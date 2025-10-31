class Money:
    def __init_(self, rub: int, kop: int):
        self.rub = rub + kop // 100
        self.kop = kop % 100


if __name__ == '__main__':
    money1 = Money(20, 120)
    money2 = Money(30, 330)
    print(f'{money1.rub = }, {money1.kop = }')
    print(f'{money2.rub = }, {money2.kop = }')
