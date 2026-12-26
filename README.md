# Five-card distributions | How much data is enough?

A Monte Carlo experiment on the gap between estimating an entire distribution and measuring rare events. The study uses uniformly sampled, unordered five-card subsets from a standard deck. There are no players, betting decisions or strategy recommendations.

**22 of 128 runs missed the rarest category entirely after 100,000 hands**, even though the mean total variation distance was only 0.00190.

![Exact frequencies and convergence](results/comparison.png)

[Notebook](study.ipynb) · [Interactive sample-size explorer](explorer.html) · [Exact counts](results/categories.csv) · [Individual runs](results/runs.csv) · [Convergence](results/convergence.csv) · [Goodness of fit](results/diagnostics.csv)

## Three independent checks

1. Derive all nine category totals with combinations. Aces can be high or low in straights. Royal flushes fall under straight flushes.
2. Enumerate all 2,598,960 subsets and compare each total with the formulas. The simulation shares the classifier with enumeration, so these two parts have correlated implementation risk.
3. Compare a separate one-million-hand sample to the exact distribution. Pearson chi-square = 3.722 on eight degrees of freedom, p = 0.8813. A high p-value does not establish that the generator is random.

## Reproduce

Python 3.12. Run from the repository root.

~~~text
python -m pip install -r requirements.txt
python -m unittest
python study.py
python figures.py
~~~

The notebook reads the generated tables and independently checks the main statistics. The standalone explorer displays recorded runs. GitHub displays the HTML source rather than running the slider.

NumPy seed 51293 spawns 129 streams. The first supplies a million-hand reference run. The other 128 supply nested samples of 100 through 100,000 hands. Checkpoints are dependent within runs. Unique physical cards are required within a hand. The full deck is restored between hands. Total simulated hands = 13,800,000, excluding exhaustive enumeration and tests.

Total variation is half the sum of absolute frequency errors. Entropy uses base-two logarithms, ignoring zero terms. The chart's shaded band describes variability across runs, not a confidence interval for their mean. This is synthetic probability research with known ground truth. Code and writing developed with AI assistance.
