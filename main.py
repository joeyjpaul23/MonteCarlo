import argparse
import time

from bsm import europeanCallPrice
from pricing import monteCarloPrice


def buildArgumentParser():

    parser = argparse.ArgumentParser(description="Monte Carlo vs Black-Scholes pricing")
    parser.add_argument("--S0", type=float, default=100.0, help="Initial stock price")
    parser.add_argument("--K", type=float, default=100.0, help="Strike price")
    parser.add_argument("--r", type=float, default=0.05, help="Risk-free rate")
    parser.add_argument("--sigma", type=float, default=0.2, help="Volatility")
    parser.add_argument("--T", type=float, default=1.0, help="Time to maturity in years")
    parser.add_argument("--steps", type=int, default=252, help="Number of time steps in each path")
    parser.add_argument("--paths", type=int, default=50000, help="Number of Monte Carlo paths")
    parser.add_argument("--antithetic", action="store_true", help="Use antithetic variates")
    parser.add_argument("--control", action="store_true", help="Use control variate adjustment")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    return parser


def main():

    parser = buildArgumentParser()
    args = parser.parse_args()

    start = time.perf_counter()
    mcPrice, mcStdErr, _, _ = monteCarloPrice(
        args.S0,
        args.K,
        args.r,
        args.sigma,
        args.T,
        args.steps,
        args.paths,
        antithetic=args.antithetic,
        controlVariate=args.control,
        seed=args.seed,
        returnPaths=False,
    )
    elapsed = time.perf_counter() - start

    bsPrice = europeanCallPrice(args.S0, args.K, args.r, args.sigma, args.T)
    diff = mcPrice - bsPrice

    print("Monte Carlo price:", f"{mcPrice:.4f}")
    print("Standard error:", f"{mcStdErr:.4f}")
    print("Paths:", args.paths, "Steps:", args.steps)
    print("Elapsed time:", f"{elapsed:.3f}s")
    print("Black-Scholes price:", f"{bsPrice:.4f}")
    print("Difference:", f"{diff:.4f}")


if __name__ == "__main__":
    main()

