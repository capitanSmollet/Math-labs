import numpy as np
from scipy.stats import norm
from scipy.stats import beta

def quantile_interval(x, q, metod, alpha=0.05):
    if n == 0 or not (0 < q < 1 and 0 < alpha < 1):
        raise ValueError("Некорректные параметры")
    sorted_x = np.sort(x)
    n = len(sorted_x)
    if metod == "normal":
        z = norm.ppf(1 - alpha / 2)
        left = n*q - z * np.sqrt(n * q * (1 - q))
        right = n*q + z * np.sqrt(n * q * (1 - q))
        left = int(np.ceil(left)) - 1
        right = int(np.floor(right))

        if left < 0:
            lower_bound = -np.inf
        else:
            lower_bound = sorted_x[left]

        if right >= n:
            upper_bound = np.inf
        else:
            upper_bound = sorted_x[right]

        return lower_bound, upper_bound
    elif metod == "beta":
        left = -1
        right = n 
        for k in range(1, n + 1):
            if beta.ppf(1 - alpha / 2, a=k, b=n-k+1) <= q:
                left = k - 1 
        for k in range(1, n + 1): 
            if beta.ppf(alpha / 2, a=k, b=n-k+1) >= q:
                right = k - 1
                break
        if left < 0:
            lower_bound = -np.inf
        else:
            lower_bound = sorted_x[left]   
        if right >= n:  
            upper_bound = np.inf        
        else:
            upper_bound = sorted_x[right]
        return lower_bound, upper_bound
    else:
        raise ValueError("Выберите 'normal' или 'beta'")