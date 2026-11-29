import numpy as np
from scipy.stats import norm
from scipy.stats import t

def confidance_interval(x, metod, alpha=0.05, a=None, b=None):
    sample = np.array(x)
    n = len(sample)
    mean = np.mean(sample)
    std = np.std(sample, ddof=1)
    if metod == 'normal':
        z = norm.ppf(1 - alpha/2) 
        margin_of_error = z * (std / np.sqrt(n))
    elif metod == 'student': 
        t_crit = t.ppf(1 - alpha/2, df=n-1)
        margin_of_error = t_crit * (std / np.sqrt(n))
    elif metod == 'hh':
        margin_of_error = (b - a) * np.sqrt(-np.log(alpha/2) / (2*n))
    else:
        raise ValueError("Invalid method. Choose 'normal', 'student', or 'hh'.")
    return (mean - margin_of_error, mean + margin_of_error)
