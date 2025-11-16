# Monte Carlo Option Pricing

A Python implementation of Monte Carlo simulation for pricing European call options using geometric Brownian motion (GBM). The project demonstrates stochastic simulation, variance reduction techniques, and comparison with the analytical Black-Scholes-Merton formula.

## Features

- **GBM Path Simulation**: Vectorized simulation of geometric Brownian motion stock price trajectories
- **Monte Carlo Pricing**: Estimate European call option prices using thousands of simulated paths
- **Black-Scholes Benchmark**: Analytical pricing formula for validation
- **Variance Reduction**:
  - Antithetic variates for improved convergence
  - Control variate adjustment using the discounted terminal stock price
- **Visualization**: Jupyter notebook with path plots, convergence analysis, and payoff distributions
- **CLI Interface**: Command-line tool for quick pricing comparisons

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd MonteCarlo

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### Command Line Usage

Basic pricing comparison:

```bash
python main.py --paths 50000 --steps 252
```

With variance reduction techniques:

```bash
python main.py --paths 50000 --steps 252 --antithetic --control --seed 42
```

Custom parameters:

```bash
python main.py --S0 110 --K 100 --r 0.05 --sigma 0.25 --T 0.5 --paths 100000
```

### Command Line Options

- `--S0`: Initial stock price (default: 100.0)
- `--K`: Strike price (default: 100.0)
- `--r`: Risk-free rate (default: 0.05)
- `--sigma`: Volatility (default: 0.2)
- `--T`: Time to maturity in years (default: 1.0)
- `--steps`: Number of time steps per path (default: 252)
- `--paths`: Number of Monte Carlo simulation paths (default: 50000)
- `--antithetic`: Enable antithetic variates
- `--control`: Enable control variate adjustment
- `--seed`: Random seed for reproducibility

### Example Output

```
Monte Carlo price: 10.4506
Standard error: 0.0842
Paths: 50000 Steps: 252
Elapsed time: 0.342s
Black-Scholes price: 10.4506
Difference: 0.0000
```

## Methodology

### Geometric Brownian Motion

Stock prices evolve under the risk-neutral measure as:

\[ dS_t = r S_t dt + \sigma S_t dW_t \]

where:
- \( S_t \) is the stock price at time \( t \)
- \( r \) is the risk-free rate
- \( \sigma \) is the volatility
- \( W_t \) is a Wiener process

Discretized using Euler-Maruyama scheme with time step \( \Delta t = T/N \):

\[ S_{t+\Delta t} = S_t \exp\left( \left(r - \frac{\sigma^2}{2}\right)\Delta t + \sigma \sqrt{\Delta t} Z \right) \]

where \( Z \sim \mathcal{N}(0,1) \) is a standard normal random variable.

### Monte Carlo Pricing

For a European call option with payoff \( \max(S_T - K, 0) \), the Monte Carlo estimate is:

\[ C_{MC} = e^{-rT} \cdot \frac{1}{N} \sum_{i=1}^{N} \max(S_T^{(i)} - K, 0) \]

where \( S_T^{(i)} \) are terminal stock prices from \( N \) simulated paths.

### Variance Reduction Techniques

**Antithetic Variates**: For each path with random shocks \( Z \), also simulate a path with shocks \( -Z \). This exploits negative correlation to reduce variance.

**Control Variate**: Uses the known expectation \( \mathbb{E}[e^{-rT} S_T] = S_0 \) to adjust the estimator:

\[ \hat{C} = C_{MC} - \beta \left( e^{-rT} S_T - S_0 \right) \]

where \( \beta = \text{Cov}(C_{MC}, e^{-rT} S_T - S_0) / \text{Var}(e^{-rT} S_T - S_0) \) is chosen to minimize variance.

### Black-Scholes Formula

The analytical call price:

\[ C_{BS} = S_0 N(d_1) - K e^{-rT} N(d_2) \]

where:

\[ d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}, \quad d_2 = d_1 - \sigma\sqrt{T} \]

and \( N(\cdot) \) is the cumulative standard normal distribution function.

## Project Structure

```
MonteCarlo/
├── gbm.py              # Geometric Brownian motion path simulation
├── pricing.py          # Monte Carlo option pricing with variance reduction
├── bsm.py              # Black-Scholes-Merton analytical pricing
├── main.py             # Command-line interface
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── research/
    └── analysis.ipynb  # Visualization and convergence analysis
```

## Visualization

The `research/analysis.ipynb` notebook includes:

- **Sample GBM Paths**: Visualize multiple simulated stock price trajectories
- **Convergence Analysis**: Track Monte Carlo estimate as the number of paths increases
- **Payoff Distribution**: Histogram of option payoffs at maturity

Run the notebook to generate interactive plots and explore the convergence behavior.

## Requirements

- Python 3.7+
- numpy
- scipy
- matplotlib

## Educational Use

This project demonstrates:
- Stochastic processes and Ito calculus applications
- Monte Carlo methods in quantitative finance
- Variance reduction techniques
- Numerical convergence analysis
- Option pricing theory

## License

[Add your license here]

## Author

[Add your name/contact here]
