from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent / 'article_figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Calibri', 'Arial', 'DejaVu Sans'], 'font.size': 12, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.axisbelow': True})
GREEN, GREY, BLUE, DARK = '#148343', '#a3a8ab', '#4e79a7', '#3e4750'

def save(fig, name, note=''):
    if note:
        fig.text(0.5, 0.025, note, ha='center', fontsize=10)
    fig.tight_layout(rect=(0, 0.065 if note else 0, 1, 0.94))
    fig.savefig(OUT / name, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close(fig)

# Figure 1: illustrative listener records, before and after sorting
records = dict(zip('ABCDEFGHIJ', [450,1200,350,7800,5600,900,3400,2100,600,4800]))
fig, axes = plt.subplots(1, 2, figsize=(12, 6), sharex=True)
fig.suptitle('Ranking ten fictional listeners', fontweight='bold', fontsize=18)
for ax, pairs, title in zip(axes, [list(records.items()), sorted(records.items(), key=lambda x:x[1], reverse=True)], ['Before sorting','After sorting']):
    names, values = zip(*pairs)
    bars = ax.barh(names, values, color=[GREEN if name=='E' else GREY for name in names])
    ax.invert_yaxis(); ax.set_xlim(0, 9300); ax.set_title(title, loc='left', fontweight='bold')
    ax.set_xlabel('Listening minutes'); ax.grid(axis='x', alpha=.15)
    ax.bar_label(bars, labels=[f'{v:,}' for v in values], padding=4, fontsize=10)
save(fig, '01_sorting.png', 'Listener E (green) moves to second place. All listening figures are hypothetical.')

# Figure 2: illustrative frequency counts
fig, ax = plt.subplots(figsize=(10, 5.5))
values = [10000,9000,8000,7000,6000]; counts = [2,3,5,12,25]
bars = ax.bar([f'{v:,}' for v in values], counts, color=[GREEN]*3+[GREY]*2)
ax.bar_label(bars, padding=4); ax.set_ylim(0,30); ax.grid(axis='y', alpha=.2)
ax.set_title('Finding a threshold with frequency counts', fontweight='bold', fontsize=18)
ax.set_xlabel('Listening minutes (highest to lowest)'); ax.set_ylabel('Number of listeners')
ax.text(.10,.68,'2 + 3 + 5 = 10 listeners\nThreshold: 8,000 minutes', transform=ax.transAxes, color=GREEN, fontweight='bold')
save(fig,'02_frequency_counts.png')

# Your measured benchmark results, in milliseconds
sizes = [10000,100000,1000000,10000000]
series = {'Full sorting':[.233,2.364,23.98,188.715], 'Selection':[.026,.678,5.68,49.788], 'Frequency counting':[1.677,5.444,10.066,29.123]}
colors = [DARK, BLUE, GREEN]

# Figure 3: benchmark scaling (logarithmic axes)
fig, ax = plt.subplots(figsize=(10,6))
for (name, times), color in zip(series.items(), colors):
    ax.plot(sizes,times, marker='o', linewidth=2, label=name, color=color)
ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xticks(sizes, ['10,000','100,000','1 million','10 million'])
ax.set_xlabel('Number of simulated listeners'); ax.set_ylabel('Median execution time (ms, log scale)')
ax.set_title('Finding the top 1% listening-time threshold', fontweight='bold', fontsize=17)
ax.legend(frameon=False); ax.grid(alpha=.18, which='major')
save(fig,'03_benchmark_scaling.png','Seven runs per operation; Python 3.14.7 / NumPy 2.5.5 on Windows. Lower is better.')

# Figure 4: benchmark at 10 million listeners
fig, ax = plt.subplots(figsize=(10,4.5))
times = [v[-1] for v in series.values()]
bars = ax.barh(list(series),times,color=colors); ax.invert_yaxis(); ax.set_xlim(0,225)
ax.bar_label(bars,labels=[f'{v:.3f} ms' for v in times],padding=5)
ax.set_xlabel('Median execution time (ms)'); ax.grid(axis='x',alpha=.18)
ax.set_title('At 10 million simulated listeners',fontweight='bold',fontsize=18)
save(fig,'04_benchmark_10m.png',f'Frequency counting took {times[0]/times[2]:.2f} times less execution time than sorting in this benchmark.')

# Figure 5: hypothetical comparison, not real Spotify statistics
fig, ax = plt.subplots(figsize=(10,4.5))
bars = ax.barh(['Davido','Dwin the Stoic'],[.5,5],color=[GREEN,BLUE]); ax.invert_yaxis(); ax.set_xlim(0,6)
ax.bar_label(bars,labels=['Top 0.5%','Top 5%'],padding=6)
ax.set_xlabel('Top percentage (smaller is a higher relative rank)'); ax.grid(axis='x',alpha=.18)
ax.set_title('Same listening time, different relative rankings',fontweight='bold',fontsize=17)
save(fig,'05_artist_comparison.png','5,000 minutes per artist. Hypothetical audiences and listening habits, not actual Spotify data.')
print(f'Created five PNG files in {OUT}')
