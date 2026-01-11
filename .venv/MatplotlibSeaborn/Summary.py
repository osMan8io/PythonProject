import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# PCA, T-SNE, uMap

# Pandas: most popular data analyze library, most used package dataFrame & series, groupBy, dataCleaning, read/write dataset

# Numpy: most popular library for advanced calculation of dataset, array, scalar(1,2,3), vector[1,2,3]=1D, matrix[[1,2],[3,4]]=2D, tensor=3D
#        norm, normalization, dot, transpose, trace, inverse, eigenvalues, eigenvectors
#        it's the best choice for fast & productive calculation tool for high dimensional datasets than other tools

# Matplot: one of the first library for graphical visualization of datasets, seaborn: created based on matplot
#          linePlot, barChart, scatterPlot, histogram, boxPlot, heatMap, peiChart

# Seaborn: we use it for more fun like graphs with animation & interactive graphs

# Matplot
# np.random.seed(42)
# data = [
#     np.random.normal(0, 1, 100),
#     np.random.normal(2, 1.5, 100),
#     np.random.normal(-1, 0.5, 100),
#     np.random.normal(3, 2, 100),
# ]
#
# labels = ['Group A', 'Group B', 'Group C', 'Group D']
#
# plt.figure(figsize=(10, 6))
# box = plt.boxplot(data, labels=labels, patch_artist=True,
#                   medianprops={'color': 'red', 'linewidth': 2},
#                   boxprops={'facecolor': 'lightblue', 'alpha': 0.7})
#
# colors = ['lightblue', 'lightgreen', 'lightyellow', 'lightcoral']
# for patch, color in zip(box['boxes'], colors):
#     patch.set_facecolor(color)
#
# plt.title('Country Graphs by Groups', fontsize=14)
# plt.xlabel('Group', fontsize=12)
# plt.ylabel('Values', fontsize=12)
# plt.grid(True, alpha=0.3, axis='y')
# plt.show()

# Seaborn
# np.random.seed(42)
# df = pd.DataFrame({
#     'Group': np.repeat(['A', 'B', 'C', 'D'], 100),
#     'Value': np.concatenate([
#         np.random.normal(0, 1, 100),
#         np.random.normal(2, 1.5, 100),
#         np.random.normal(-1, 0.5, 100),
#         np.random.normal(3, 2, 100),
#     ])
# })
#
# plt.figure(figsize=(10, 6))
# sns.violinplot(data=df, x='Group', y='Value', hue='Group', inner='quartile', palette='Set2', cut=0)
# plt.xlabel('Group', fontsize=12)
# plt.ylabel('Value', fontsize=12)
# plt.grid(True, alpha=0.3)
# plt.show()

iris = sns.load_dataset('iris')

pair_plot = sns.pairplot(iris, hue='species',
                         palette='Set2',
                         diag_kind='kde',
                         plot_kws={'alpha': 0.7, 's': 30},
                         diag_kws={'fill': True})

pair_plot.figure.suptitle('Iris Plants mating Graph', fontsize=16, y=1.02)
plt.tight_layout()
plt.show()


