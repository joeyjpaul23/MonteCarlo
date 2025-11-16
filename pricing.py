import numpy as np

from gbm import gbmPaths


def monteCarloPrice(S0, K, r, sigma, T, steps, nPaths, antithetic=False, controlVariate=False, seed=None, returnPaths=False):

    # Error check #

    if K < 0:
        raise ValueError("K must be non-negative")
    if T <= 0:
        raise ValueError("T must be greater than 0")
    if steps <= 0:
        raise ValueError("steps must be greater than 0")
    if nPaths <= 0:
        raise ValueError("nPaths must be greater than 0")

    # Simulate GBM paths under risk-neutral drift (mu = r) #

    paths = gbmPaths(S0, r, sigma, T, steps, nPaths, antithetic=antithetic, seed=seed)
    terminalPrices = paths[:, -1]

    # Payoff computation #

    payoffs = np.maximum(terminalPrices - K, 0.0)
    discountFactor = np.exp(-r * T)
    discountedPayoffs = discountFactor * payoffs

    # Control variate adjustment (discounted terminal price has mean S0) #

    if controlVariate:
        discountedTerminal = discountFactor * terminalPrices
        controlResidual = discountedTerminal - S0
        covariance = np.cov(discountedPayoffs, controlResidual, ddof=1)[0, 1]
        variance = np.var(controlResidual, ddof=1)

        if variance > 0:
            beta = covariance / variance
            discountedPayoffs = discountedPayoffs - beta * controlResidual

    priceEstimate = np.mean(discountedPayoffs)
    stderrEstimate = np.std(discountedPayoffs, ddof=1) / np.sqrt(discountedPayoffs.shape[0])

    if returnPaths:
        return priceEstimate, stderrEstimate, paths, payoffs

    return priceEstimate, stderrEstimate, None, payoffs

