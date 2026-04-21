import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# 1. Define the Event Class
class Event:
    def __init__(self, years, y_pos, label, color):
        self.years = years
        self.y_pos = y_pos
        self.label = label
        self.color = color

# 2. Set Professional Dark Theme
plt.style.use('dark_background')

# 3. Data Loading & Initial Cleaning
file_name = 'wb_data.xlsx'
df = pd.read_excel(file_name)
df = df.dropna(subset=['Country Name'])
df.set_index('Country Name', inplace=True)

# 4. FIX: Process Year Columns as Integers (Prevents squashed chart)
year_columns = [col for col in df.columns if '[' in col]
df_clean = df[year_columns].copy()
df_clean.columns = [int(col.split(' ')[0]) for col in df_clean.columns]

# 5. Target Country Selection & Conversion
target_countries = ['Saudi Arabia', 'Egypt', 'Israel', 'Iran']
plot_data = df_clean.loc[target_countries].T.apply(pd.to_numeric)

# 6. Initialize Plot
fig, ax = plt.subplots(figsize=(15, 10))

# 7. Custom Color Mapping (Saudi Gold Highlight)
colors = {
    'Saudi Arabia': '#FFD700',  # Gold
    'Egypt': "#178EB9",         # Sky Blue
    'Israel': '#FF4500',        # Orange Red
    'Iran': "#438D43"           # Lime Green
}

# 8. Plot Each Country Individually
for country in target_countries:
    ax.plot(plot_data.index, plot_data[country], 
            label=country, 
            color=colors[country], 
            marker='o')
          

# 9. Smart Y-Axis Formatter (T for Trillion, B for Billion)
ylim = plot_data.max().max()

def format_gdp(x, pos):
    if x >= 1e12: 
        return f'{x/1e12:g}T'
    elif x >= 1e9: 
        return f'{x/1e9:g}B'
    return f'{x:g}'

ax.yaxis.set_major_formatter(ticker.FuncFormatter(format_gdp))
ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True)) # Clean year numbers

# 10. Chart Labels and Grid
plt.title(' Comparison', fontsize=22, fontweight='bold', pad=40)
plt.xlabel('Year', fontsize=15, labelpad=15)
plt.ylabel('GDP (USD)', fontsize=15, labelpad=13)
plt.grid(True, linestyle=':', alpha=0.3)

# 11. Add Timeline Events
events = [
    Event(2008, ylim * 0.45, 'Global Financial\nCrisis (2008)', 'white'),
    Event(2014, ylim * 0.75, 'Oil Price\nDrop (2014)', "#CDCDCD"),
    Event(2020, ylim * 0.90, 'COVID-19\nPandemic (2020)', "#DE45B5"),
    Event(2022, ylim * 0.80, 'Saudi GDP\nExceeds $1T (2022)', '#FFD700')
]

for e in events:
    ax.axvline(e.years, color=e.color, linestyle='--', alpha=0.4)
    ax.text(e.years, e.y_pos, e.label, color=e.color, 
            fontsize=11, fontweight='bold', ha='center',
            bbox=dict(facecolor='black', alpha=0.7, edgecolor='none'))

# 12. Final Layout
plt.legend(loc='upper left', prop={'size': 13}, frameon=False)
plt.tight_layout()
plt.show()
