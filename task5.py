import numpy as np
np.random.seed(11)
def est(x):
    return np.mean(x)
def bootci(est, x):
    result = []
    for i in range(1000):
        sample = np.random.choice(x, size=len(x), replace=True)
        result.append(est(sample))
    answer = np.quantile(result, [0.025, 0.975])
    return answer