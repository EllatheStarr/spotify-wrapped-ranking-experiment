# Spotify Wrapped ranking experiment

How can we find the listening-time threshold for the top 1% of an artist's listeners without sorting the entire audience?

This project accompanies my Substack article, [How Spotify Knows You're in the Top 1% of an Artist's Listeners](https://emmanuellauwudia.substack.com/p/how-spotify-knows-youre-in-the-top). It explores possible solutions using synthetic data, not Spotify's actual ranking algorithm or listener records.. It explores possible solutions using synthetic data, not Spotify's actual ranking algorithm or listener records.

## Experiment

Three methods find the same order statistic: full sorting (`numpy.sort`), partition-based selection (`numpy.partition`), and frequency counting (`numpy.bincount` followed by cumulative counts and `numpy.searchsorted`). For an audience of n listeners, k = ceil(n / 100), and the threshold is the value at zero-based index n - k in ascending order.

The benchmark generates four datasets from a log-normal distribution (mean 6 and standard deviation 1.5 in log space), with seed 42, converts values to integer minutes and clips them to 1–459,360. Each method runs seven times in fixed order; the median elapsed time is recorded in milliseconds. Data generation is outside the timed section. The script asserts that all methods agree.

## Results

Recorded on Windows (AMD64), Python 3.14.7, NumPy 2.5.5.

| Listeners | Sorting (ms) | Selection (ms) | Frequency counting (ms) |
| ---: | ---: | ---: | ---: |
| 10,000 | 0.233 | 0.026 | 1.677 |
| 100,000 | 2.364 | 0.678 | 5.444 |
| 1,000,000 | 23.980 | 5.680 | 10.066 |
| 10,000,000 | 188.715 | 49.788 | 29.123 |

Selection was fastest at the first three tested sizes. At ten million listeners, frequency counting was fastest, with a 6.48x speedup relative to sorting. All three methods returned a threshold of 13,218 minutes at that size. Of ten million records, 99,986 exceeded the threshold and 17 equalled it. Including all ties yields 100,003 qualifying records.

![Benchmark comparison](article_figures/04_benchmark_10m.png)

## Reproduce the experiment

From the repository directory, using Python (the original run used 3.14.7):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe spotify_percentile_benchmark.py
.\.venv\Scripts\python.exe generate_figures.py
.\.venv\Scripts\python.exe generate_tables.py
```

On macOS/Linux use `.venv/bin/python` instead of `.\.venv\Scripts\python.exe`.

The benchmark writes `spotify_percentile_benchmark_results.csv` (a fresh local run, ignored by Git). `published_results.csv` preserves the original Windows measurements. The visualisation scripts intentionally contain the published measurements as constants, so they recreate the article visuals rather than plotting new runs automatically. To plot a new run, update those constants. Matplotlib's version was not recorded for the original run and fonts can vary across systems.

## Repository contents

- `spotify_percentile_benchmark.py`: benchmark and threshold agreement check.
- `published_results.csv`: original measured results, transcribed from the Windows terminal output.
- `generate_figures.py`: five article figures.
- `generate_tables.py`: twelve article tables, including supplementary tables omitted from the final article.
- `article_figures/` and `article_tables/`: generated PNGs.
- `requirements.txt`: Python dependencies.

## Limitations

These are synthetic data and single-machine measurements, not Spotify performance measurements. Artist examples are hypothetical. The benchmark measures finding one threshold, not calculating every listener's rank or end-to-end distributed processing. Results depend on value range, data distribution, implementation, hardware and run order. CPU and RAM were not recorded. Timing and potentially generated samples can vary with environment and library version.

## Further reading
- [How Spotify Knows You're in the Top 1% of an Artist's Listeners](https://emmanuellauwudia.substack.com/p/how-spotify-knows-youre-in-the-top)
- [The Tech Behind Spotify Wrapped](https://emmanuellauwudia.substack.com/p/the-tech-behind-spotify-wrapped)
- [NumPy partition](https://numpy.org/doc/stable/reference/generated/numpy.partition.html)
- [NumPy bincount](https://numpy.org/doc/stable/reference/generated/numpy.bincount.html)
- [NumPy cumsum](https://numpy.org/doc/stable/reference/generated/numpy.cumsum.html)
- [NumPy searchsorted](https://numpy.org/doc/stable/reference/generated/numpy.searchsorted.html)
- [Apache Beam ApproximateQuantiles](https://beam.apache.org/documentation/transforms/java/aggregation/approximatequantiles/)
