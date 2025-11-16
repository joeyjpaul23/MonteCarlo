import numpy as np
import scipy.stats as stats

def europeanCallPrice(S0, K, r, sigma, T):

    # Error check #

    if S0 <= 0:
        raise ValueError("S0 must be greater than 0")
    if K <= 0:
        raise ValueError("K must be greater than 0")
    if sigma <= 0:
        raise ValueError("sigma must be greater than 0")
    if T <= 0:
        raise ValueError("T must be greater than 0")

    # BSM formula #

    d1 = (np.log(S0 / K) + (r + 0.5 * (sigma ** 2)) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    bsm = S0 * stats.norm.cdf(d1) - K * np.exp(-r * T) * stats.norm.cdf(d2)
    return bsm