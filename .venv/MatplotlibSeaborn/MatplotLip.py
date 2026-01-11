import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

# use_case: to visualize data, to make graphics, to see research-results, to see models current stage

# Lineplot
month = [1,2,3,4,5,6]
sales = [100,120,90,150,200,180]

plt.plot(month,sales)
plt.xlabel('Time')
plt.ylabel('Value')
plt.title('Sample Line Plot')
# plt.show()

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2= np.cos(x)

plt.figure(figsize=(10, 6))
plt.plot(x,y1, label='sin(x) function', color='blue', linewidth=2)
plt.plot(x,y2, label='cos(x) function', color='red', linewidth=2, linestyle='dashed')

plt.title('Sin Functions', fontsize=16)
plt.xlabel('X Value', fontsize=12)
plt.ylabel('Y Value', fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=12)
plt.tight_layout()

# plt.show()

# Scatterplot
study_h = [5,10,15,20,25,30,35,40,45,50]
result = [55,60,65,70,75,80,85,88,92,95]

plt.figure(figsize=(10, 6))
plt.scatter(study_h, result, s=100, c=result, cmap='viridis', alpha=0.7)
plt.title('Student Performance', fontsize=16)
plt.xlabel('Weekly Study Hours', fontsize=12)
plt.ylabel('Exam Results(%)', fontsize=12)
plt.colorbar(label='Result')
plt.grid(True, alpha=0.3) # alpha = opacity

z = np.polyfit(study_h, result, 1)
p = np.poly1d(z)
plt.plot(study_h, p(study_h), 'r--', alpha=0.7)

plt.show()

# Boxplot NOTE: commonly used for research
data = np.random.rand(100)
plt.boxplot(data)
plt.title('Box Plot', fontsize=16)
plt.show()

# Histogram_plot
data = np.random.rand(1000)
plt.hist(data, bins=40)
plt.title('Histogram', fontsize=16)
plt.show()

# Heatmap
data = sns.load_dataset('iris')
corr = data.corr(numeric_only=True)
sns.heatmap(corr, annot=True)
plt.title('Heatmap', fontsize=16)
plt.show()

