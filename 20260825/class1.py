class Calc:
    # コンストラクタ：インスタンス作成時に二つの数値を受け取る
    def __init__(self, a, b):
        self.a = a
        self.b = b

    # 足し算のメソッド
    def add(self):
        result = self.a + self.b
        print(f"Result: {result}")

# インスタンスを作成
calc = Calc(3, 5)

# プロパティにアクセス
print(calc.a)
print(calc.b)

# メソッドを呼び出す
calc.add()      # -> Result: 8

# プロパティの値を変更することも可能
calc.a = 10
calc.add()      # -> Result: 15