# 再帰
# 関数の中で同じ関数を呼び出す。


# 階乗を計算するプログラム
# 再帰のテクニックを使うとシンプルに書くことができます。
def factorial(n):
    if n > 0:
        return n * factorial(n - 1)
    else:
        return 1

print(factorial(5))


# フィボナッチ数列
# 1 1 2 3 5 8 13 21 34

def fib(n):
  if n == 0 or n == 1:
      return 1
  else:
      return fib(n-1) + fib(n-2)

print(fib(10))     # 10項目の値の出力