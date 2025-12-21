
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("nba_draft.csv")
top_df = pd.read_csv('nba_number_one_picks.csv')
top_mean = top_df.groupby('draft_year')['pts_per_game'].mean()

filtered_df = df[df['pick_overall'] != 1]
grouped_mean = filtered_df.groupby('draft_year')['pts_per_game'].mean()

xpoints = np.array(grouped_mean.index)
ypoints = np.array(grouped_mean.values)

xpoints1 = np.array(top_mean.index)
ypoints1 = np.array(top_mean.values)

plt.plot(xpoints, ypoints, color = 'Black', label = 'Black = draft class')
plt.plot(xpoints1, ypoints1, color = 'Red', label = 'Red = top picks' )
plt.xlabel('Draft year')
plt.ylabel('Points per game')
plt.title('How do Number 1 picks Stand Out')

plt.legend()
plt.show()
