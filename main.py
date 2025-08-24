# main.py
# day1 Hello World program

print("Hello, day1!") 
# pythonはセミコロン不要

# 変数宣言も型指定不要
# いきなり変数名をつけて代入できる
# 文字列はシングルクォートでもダブルクォートでもOK
message = "Hello, Python!"
print(message)
quorteMessage = 'He said, "Hello!"'
print(quorteMessage)

x = 10
print(x)
y = 3.14
print(y)

# 型の確認
print(type(message))  # <class 'str'>
print(type(x))        # <class 'int'> 
print(type(y))        # <class 'float'>

# Pythonは動的型付け言語
# 変数の型は実行時に決まる
x = "Now I'm a string"
print(x)
print(type(x))       # <class 'str'>
# 変数xはint型からstr型に変わった
# 動的型付け言語の特徴  
# 変数の型を気にせずにコードを書ける
# ただし、型エラーは実行時に発生するので注意    

# 型を指定したい場合は型ヒントを使う
age: int = 25
height: float = 175.5   
name: str = "Alice"
is_student: bool = True
print(age, height, name, is_student)
print(type(age), type(height), type(name), type(is_student))    

# 型ヒントはあくまでヒントであり、実行時には型チェックされない
weight: float = "eighty"  # 本来はfloat型だが、str型を代入してもエラーにならない
print(weight)             # eighty
print(type(weight))      # <class 'str'>

# 複数の変数に同じ値を代入することもできる
a = b = c = 100
print(a, b, c)
# 複数の変数に異なる値を同時に代入することもできる
x, y, z = 1, 2.5, "three"
print(x, y, z)
# 変数名は英数字とアンダースコアを使える
# 数字で始めることはできない
# 大文字と小文字は区別される
my_variable = 10
My_Variable = 20

print(my_variable, My_Variable)  # 10 20
# 変数名は意味のある名前をつけることが推奨される
# 例: user_name, total_price, is_active など
# 予約語（キーワード）は変数名に使えない
# 例: if, else, for, while, def, return など
# 予約語の一覧は以下で確認できる
import keyword
print(keyword.kwlist)
# ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await',
#  'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except',
#  'finally', 'for', 'from', 'global', 'if', 'import
#  'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise',
#  'return', 'try', 'while', 'with', 'yield']
# 変数の削除はdel文を使う
del my_variable
# print(my_variable)  # NameError: name 'my_variable' is not defined
# 変数my_variableは削除されたので参照できない

print("End of day1")


