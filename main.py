class Money(object):
    def __init__(self, rub: int, kop: int):
        self.rub = rub + kop // 100
        self.kop = kop % 100

    def get_rub(self):
        return self.rub

    def get_kop(self):
        return self.kop

    def __str__(self) -> str:
        return f'{self.rub} руб. {self.kop} коп.'

    def __add__(self, other):
        return Money(self.rub + other.rub, self.kop + other.kop)

    def __sub__(self, other):
        ''' - '''
        pass


    def __truediv__(self, other):
        ''' / '''
        pass


if __name__ == '__main__':
    money1 = Money(20, 120)
    money2 = Money(30, 330)
    print(f'{money1.rub = }, {money1.kop = }')
    print(f'{money2.rub = }, {money2.kop = }')

    print(f'{money1.get_rub() = }, {money1.get_kop() = }')
    print(money1)
    print(money2)
    money3 = money1 + money2
    print('Атрибуты экземпляра: ', vars(money1))
