# encoding="utf-8"
#ZeroDivisionError, try, expect, ZeroDivisionError,ValueError,TypeError, count_words()
try:
    dividend = int(input("Dividendo: "))
    divisor = int(input("Divisor: "))
    result = dividend / divisor
except ZeroDivisionError:
  print("Dividendo invalido")
else:
    print(result)
