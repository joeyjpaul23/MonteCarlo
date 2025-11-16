
import numpy as np


def gbmPaths(S0, mu, sigma, T, steps, nPaths, antithetic=False, seed=None):

    # Error check #

    if S0 <= 0:
        raise ValueError("S0 must be greater than 0")
    if sigma < 0:
        raise ValueError("sigma must be non-negative")
    if T <= 0:
        raise ValueError("T must be greater than 0")
    if steps <= 0:
        raise ValueError("steps must be greater than 0")
    if nPaths <= 0:
        raise ValueError("nPaths must be greater than 0")

    # Time grid setup #

    dt = T / steps
    drift = (mu - 0.5 * sigma ** 2) * dt
    diffusion = sigma * np.sqrt(dt)

    rng = np.random.default_rng(seed)
    shocks = rng.standard_normal(size=(nPaths, steps))

    if antithetic:
        shocks = np.concatenate([shocks, -shocks], axis=0)

    logReturns = drift + diffusion * shocks
    cumulativeLogReturns = np.cumsum(logReturns, axis=1)

    paths = np.empty((logReturns.shape[0], steps + 1))
    paths[:, 0] = S0
    paths[:, 1:] = S0 * np.exp(cumulativeLogReturns)

    return paths