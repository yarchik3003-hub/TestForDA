import pandas as pd
import numpy as np

#функция для вычисления медианы
def med(series):
    res = series.median()
    return res
    print(res)

#функция для вычисления среднего
def mean(series1):
    res1 = series1.mean()
    return res1
    print(res1)


array = [12, 13, 14, 15, 16, 145]
new_array = pd.Series(array)

print(f"Медиана: {med(new_array)}")
print(f"Среднее: {mean(new_array)}")

