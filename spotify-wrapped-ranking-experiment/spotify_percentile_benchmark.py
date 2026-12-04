"""Synthetic top-1% threshold benchmark; not Spotify's implementation."""
import csv
import platform
import statistics
import time
import numpy as np

rng = np.random.default_rng(42)
rows = []
print(platform.python_version(), np.__version__, platform.machine())
for n in (10_000, 100_000, 1_000_000, 10_000_000):
    a = np.clip(rng.lognormal(6, 1.5, n).astype(np.int64), 1, 459360)
    k = (n + 99) // 100
    idx = n - k
    def sort():
        return np.sort(a)[idx]
    def select():
        return np.partition(a, idx)[idx]
    def hist():
        c = np.bincount(a)
        return np.searchsorted(np.cumsum(c), idx + 1)
    vals = []
    for f in (sort, select, hist):
        times = []
        for _ in range(7):
            t = time.perf_counter()
            v = f()
            times.append((time.perf_counter() - t) * 1000)
        vals.append((int(v), round(statistics.median(times), 3)))
    assert len({v for v, _ in vals}) == 1
    threshold = vals[0][0]
    row = [n, *(t for _, t in vals), threshold, int(a.max()), int(np.count_nonzero(a > threshold)), int(np.count_nonzero(a == threshold))]
    rows.append(row)
    print(row)
with open('spotify_percentile_benchmark_results.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['listeners','sort_ms','selection_ms','histogram_ms','threshold_minutes','max_minutes','above_threshold','equal_threshold'])
    w.writerows(rows)
