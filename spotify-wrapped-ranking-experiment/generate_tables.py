"""Generate the 12 tables for the Spotify fan-ranking article.
Run: python generate_tables.py
Dependency: matplotlib (python -m pip install matplotlib)
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = Path(__file__).resolve().parent / 'article_tables'
OUT.mkdir(exist_ok=True)
fonts = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams['font.family'] = next(f for f in ['Calibri', 'Arial', 'Carlito', 'Liberation Sans', 'DejaVu Sans'] if f in fonts)
plt.rcParams['savefig.facecolor'] = 'white'

# Each table uses the figures in the article, including the author's benchmark.
def save_table(filename, headers, rows, widths=None, highlights=(), note=None):
    n = len(headers)
    widths = widths or [1/n]*n
    longest = max(max(str(c).count('\n')+1 for c in r) for r in [headers, *rows])
    row_height = .44 + .20*(longest-1)
    height = (len(rows)+1)*row_height + (.55 if note else .16)
    width = 9 if n >= 4 else 7.6
    fig, ax = plt.subplots(figsize=(width, height))
    fig.subplots_adjust(left=.025, right=.975, top=.98, bottom=.12 if note else .035)
    ax.axis('off')
    table = ax.table(cellText=rows, colLabels=headers, colWidths=widths,
                     cellLoc='left', colLoc='left', bbox=[0,0,1,1])
    table.auto_set_font_size(False)
    table.set_fontsize(12 if n>=4 else 13)
    for (r,c), cell in table.get_celld().items():
        cell.set_edgecolor('#d8dedb')
        cell.set_linewidth(.55)
        cell.PAD = .065
        txt = cell.get_text()
        txt.set_color('#202823')
        if r == 0:
            cell.set_facecolor('#e6eee9')
            txt.set_weight('bold')
        else:
            cell.set_facecolor('#ffffff' if r%2 else '#f6f8f7')
        if (r,c) in highlights:
            cell.set_facecolor('#def4e5')
            txt.set_weight('bold')
            txt.set_color('#146c36')
    if note:
        fig.text(.025,.035,note,fontsize=10,color='#59635e',va='bottom')
    path = OUT / filename
    fig.savefig(path, dpi=300, bbox_inches='tight', pad_inches=.10)
    plt.close(fig)
    print(path.name)

save_table('01_top_percentages.png', ['Ranking','Number of listeners'],
    [['Top 10%','1,000,000'],['Top 1%','100,000'],['Top 0.1%','10,000'],['Top 0.01%','1,000'],['Top 0.001%','100']],
    highlights=[(2,0),(2,1)], note='Hypothetical audience of 10 million listeners.')

records = [('A',450),('B',1200),('C',350),('D',7800),('E',5600),('F',900),('G',3400),('H',2100),('I',600),('J',4800)]
save_table('02_original_listening_records.png',['Listener','Minutes listened'],
    [[u,f'{m:,}'] for u,m in records], highlights=[(5,0),(5,1)], note='Illustrative listening data.')
save_table('03_sorted_listening_records.png',['Rank','Listener','Minutes listened'],
    [[i,u,f'{m:,}'] for i,(u,m) in enumerate(sorted(records,key=lambda x:x[1],reverse=True),1)],
    widths=[.20,.30,.50], highlights=[(2,0),(2,1),(2,2)], note='Illustrative listening data, sorted in descending order.')
save_table('04_listening_frequencies.png',['Listening minutes','Number of listeners'],
    [['10,000','2'],['9,000','3'],['8,000','5'],['7,000','12'],['6,000','25']],
    highlights=[(3,0),(3,1)], note='Illustrative data; the tenth highest listener has 8,000 minutes.')
save_table('05_benchmark_results.png',['Listeners','Sorting (ms)','Selection (ms)','Frequency\ncounting (ms)'],
    [['10,000','0.233','0.026','1.677'],['100,000','2.364','0.678','5.444'],['1,000,000','23.980','5.680','10.066'],['10,000,000','188.715','49.788','29.123']],
    widths=[.23,.24,.24,.29], highlights=[(1,2),(2,2),(3,2),(4,3)], note='Median of seven runs on synthetic data; green indicates the fastest method.')
save_table('06_algorithm_complexity.png',['Approach','Time complexity','Useful when'],
    [['Comparison-based\nsorting','O(n log n)','We need an ordered dataset\nor individual rankings'],['Direct counting','O(n)','We need one listener’s rank'],['Quickselect','O(n) on average','We need a particular\nranking boundary'],['Frequency counting','O(n + M)','Values are discrete and\ntheir range is manageable']],
    widths=[.29,.25,.46], note='n = number of listeners; M = range of possible listening-time values.')
save_table('07_listening_thresholds.png',['Number of listeners','Top 1% threshold (minutes)'],
    [['10,000','13,859'],['100,000','13,690'],['1,000,000','13,194'],['10,000,000','13,218']], highlights=[(4,0),(4,1)],note='Synthetic benchmark data; all three methods agreed.')
save_table('08_boundary_ties.png',['Listening time','Number of listeners'],
    [['More than 13,218 minutes','99,986'],['Exactly 13,218 minutes','17'],['Required number of\nqualifying listeners','100,000']],
    widths=[.65,.35], highlights=[(2,0),(2,1)],note='Including all ties gives 100,003 qualifying listeners.')
save_table('09_ranking_conventions.png',['Listener','Minutes','Competition\nrank','Dense\nrank'],
    [['A','9,000','1','1'],['B','8,000','2','2'],['C','8,000','2','2'],['D','7,000','4','3'],['E','6,000','5','4']],
    highlights=[(2,2),(2,3),(3,2),(3,3)],note='Illustrative example showing two ways of handling ties.')
save_table('10_user_artist_records.png',['User ID','Artist','Total minutes'],
    [['U001','Davido','5,000'],['U001','Dwin the Stoic','5,000'],['U002','Davido','2,400'],['U002','Dwin the Stoic','800'],['U003','Davido','12,000'],['U004','Dwin the Stoic','7,500']],
    widths=[.23,.45,.32],note='Hypothetical aggregated user-artist records.')
save_table('11_distributed_frequencies.png',['Minutes','Computer 1','Computer 2','Computer 3','Combined'],
    [['5,000','120','95','110','325'],['6,000','80','70','65','215'],['7,000','45','50','40','135']],
    widths=[.18,.205,.205,.205,.205],highlights=[(1,4),(2,4),(3,4)],note='Illustrative local frequency counts and their combined totals.')
save_table('12_artist_comparison.png',['Metric','Davido','Dwin the Stoic'],
    [['Total listeners','10,000,000','10,000'],['My listening minutes','5,000','5,000'],['People who listened\nlonger than me','49,999','499'],['My rank','50,000','500'],['My top percentage','0.5%','5%']],
    widths=[.48,.25,.27],highlights=[(5,1),(5,2)],note='Hypothetical figures, not actual artist or fan statistics.')
print(f'\nDone: 12 table images saved to {OUT}')
