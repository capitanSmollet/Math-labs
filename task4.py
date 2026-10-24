import numpy as np
import scipy.stats as stats

np.random.seed(42)        #генерация выборки
sample = np.random.normal(loc=0, scale=1, size=10)

estimate_math_expectation = np.mean(sample)  # математическое ожидание
median = np.median(sample)  # медиана
baised_var = np.var(sample, ddof=0)  # смещенная дисперсия
unbaised_var = np.var(sample, ddof=1)  # несмещенная дисперсия
std_bv = np.std(sample, ddof=0)  # стандартное отклонение оп смещенной дисперсии
std_uv = np.std(sample, ddof=1)  # стандартное отклонение оп несмещенной дисперсии
skewness = stats.skew(sample, bias=False)  # коэффициент асимметрии 
kurtosis = stats.kurtosis(sample, fisher=True, bias=False)  # коэффициент эксц

print("оценка математического ожидания:", estimate_math_expectation)
print("медиана:", median)
print("смещенная дисперсия:", baised_var)
print("несмещенная дисперсия:", unbaised_var)
print("смещенное стандартное отклонение:", std_bv)
print("несмещенное стандартное отклонение:", std_uv)
print("коэффициент асимметрии:", skewness)
print("коэффициент эксцесса:", kurtosis)