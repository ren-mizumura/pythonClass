class Calc1:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        print(f"{self.a} + {self.b} = {self.a + self.b}")

    # ここに sub() を追加
    def sub(self):
        print(f"{self.a} - {self.b} = {self.a - self.b}")


class Calc2(Calc1):
    def mul(self):
        print(f"{self.a} * {self.b} = {self.a * self.b}")

    def div(self):
        print(f"{self.a} / {self.b} = {self.a / self.b}")

c2 = Calc2(6, 3)
c2.add()
c2.mul()
c2.div()