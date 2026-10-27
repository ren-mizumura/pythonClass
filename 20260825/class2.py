# 複数のメソッドを持つクラス
class Calc:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        print(f"{self.a} + {self.b} = {self.a + self.b}")

    def sub(self):
        print(f"{self.a} - {self.b} = {self.a - self.b}")

# 複数のインスタンスを作成
calc1 = Calc(10, 3)
calc1.add()     # -> 10 + 3 = 13
calc1.sub()     # -> 10 - 3 = 7

calc2 = Calc(100, 50)
calc2.add()     # -> 100 + 50 = 150
calc2.sub()     # -> 100 - 50 = 50