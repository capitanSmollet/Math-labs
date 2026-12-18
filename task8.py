import numpy as np
from scipy.stats import chi2

def variance_interval(x, metod, alpha=0.05, B=1000):
    if len(x) < 2 or not (0 < alpha < 1) or B <= 0:
        raise ValueError("Некорректные параметры")
    if metod == 'bootstrap':
        results = []
        for i in range(B):
            sample = np.random.choice(x, size=len(x), replace=True)
            results.append(np.var(sample, ddof=1))
        var_ci =  np.quantile(results, [alpha / 2, 1 - alpha / 2])
        return var_ci, np.sqrt(var_ci)
        
    elif metod == 'chi2':
        n = len(x)
        sample_variance = np.var(x, ddof=1)
        chi2_lower = (n - 1) * sample_variance / chi2.ppf(1 - alpha / 2, df=n - 1)
        chi2_upper = (n - 1) * sample_variance / chi2.ppf(alpha / 2, df=n - 1)
        var_ci = np.array([chi2_lower, chi2_upper])
        return var_ci, np.sqrt(var_ci)
    else:
        raise ValueError("Выберите 'bootstrap' или 'chi2' в качестве метода")