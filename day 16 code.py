# -*- coding: utf-8 -*-
"""
Created on Thu Sep  4 11:10:35 2025

@author: Riya Putti
"""

import matplotlib.pyplot as plt  # Library for creating plots and visualizations
import numpy as np  # Library for numerical computing
import pandas as pd  # Library for data manipulation and analysis
import seaborn as sns  # Library for creating plots and visualizations

cars = pd.read_csv(r"C:\AISPRY\Modules\EDA\Cars.csv")

cars.info()
plt.scatter(x= cars['HP'], y = cars['MPG'])

plt.scatter(x = cars['HP'], y = cars['SP'], color = 'green')

cars.corr()
cars[['HP', 'MPG']].corr()

sns.heatmap(cars.corr(), annot = True, cmap = "coolwarm") 

plt.title("Correlation Heatmap - Cars Dataset")

plt.show()

cars.var()

cars.cov()

cars.corr()

sns.pairplot(cars)
plt.title("Pair Plot - Cars Dataset")
plt.show()


import pandas as pd
df = pd.read_csv(r"C:\AISPRY\Modules\EDA\education.csv")

pip install sweetviz
import sweetviz as sv

s = sv.analyze(df)

s.show_html()


import dtale
import pandas as pd

df = pd.read_csv(r"C:\AISPRY\Modules\EDA\education.csv")
d = dtale.show(df, host = 'localhost', port = 8000)
d.open_browser()

pip install --upgrade ydata-profiling
import pandas as pd
from ydata_profiling import ProfileReport
import os

# Generate and save EDA report
profile = ProfileReport(df, title = "Education", explorative = True)
output_file = "Education.html"
profile.to_file(output_file)

print(f"✅ Report saved at: {os.path.abspath(output_file)}")

# Re-import necessary libraries after reset
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Example dataset: Students' scores in different subjects
data = {
    "Subject": ["Math"]*8 + ["Science"]*8 + ["English"]*8,
    "Score": [78, 85, 92, 88, 74, 95, 67, 80,
              56, 62, 75, 71, 68, 74, 70, 65,
              88, 91, 84, 79, 77, 82, 86, 90]
}
df = pd.DataFrame(data)

# Strip plot
plt.figure(figsize=(8,6))
sns.stripplot(x="Subject", y="Score", data=df, jitter=True, size=7, color="royalblue")

# Adding labels and title
plt.xlabel("Subjects", fontsize=12)
plt.ylabel("Scores", fontsize=12)
plt.title("Strip Plot of Students' Scores by Subject", fontsize=14, fontweight="bold")
plt.show()


data = {
    "Subject": ["Math"]*8 + ["Science"]*8 + ["English"]*8,
    "Score": [78, 85, 92, 88, 74, 95, 67, 80,
              56, 62, 75, 71, 68, 74, 70, 65,
              88, 91, 84, 79, 77, 82, 86, 90]
}
df = pd.DataFrame(data)

# Violin plot
plt.figure(figsize=(8,6))
sns.violinplot(x="Subject", y="Score", data=df, palette="muted")

# Adding labels and title
plt.xlabel("Subjects", fontsize=12)
plt.ylabel("Scores", fontsize=12)
plt.title("Violin Plot of Students' Scores by Subject", fontsize=14, fontweight="bold")
plt.show()

pip install stemgraphic
import stemgraphic
import numpy as np
import matplotlib.pyplot as plt
pip install "dask<2022.10.0"

scores = [78, 85, 69, 92, 74, 88, 95, 67, 80, 72, 90, 76, 84]

fig, ax = stemgraphic.stem_graphic(np.array(scores))  # ✅ convert to numpy
plt.show()

pip install mplfinance
import mplfinance as mpf
import pandas as pd

# Example dataset: Stock prices
data = {
    "Open": [100, 102, 104, 103, 105],
    "High": [103, 106, 107, 108, 109],
    "Low": [99, 101, 102, 100, 104],
    "Close": [102, 104, 103, 107, 108]
}
dates = pd.date_range("2023-01-01", periods=5)
df = pd.DataFrame(data, index=dates)

# Generate candlestick plot
mpf.plot(df, type="candle", style="charles", title="Candlestick Plot Example", ylabel="Price")

import matplotlib.pyplot as plt

# Example dataset: Students' favorite subjects
subjects = ["Math", "Science", "English", "History", "Art"]
students_count = [45, 30, 25, 20, 15]

# Pie chart
plt.figure(figsize=(8,6))
plt.pie(students_count, labels=subjects, autopct="%1.1f%%", startangle=90, colors=plt.cm.Paired.colors)

# Add title
plt.title("Pie Chart of Students' Favorite Subjects", fontsize=14, fontweight="bold")
plt.show()

import matplotlib.pyplot as plt
import pandas as pd

# Example dataset: Daily sales over 10 days
dates = pd.date_range(start="2023-01-01", periods=10, freq="D")
sales = [100, 120, 150, 130, 160, 180, 170, 200, 210, 190]

# Create a DataFrame
df = pd.DataFrame({"Date": dates, "Sales": sales})

# Time Series Plot
plt.figure(figsize=(8,6))
plt.plot(df["Date"], df["Sales"], marker="o", linestyle="-", color="teal")

# Add labels and title
plt.xlabel("Date", fontsize=12)
plt.ylabel("Sales", fontsize=12)
plt.title("Time Series Plot of Daily Sales", fontsize=14, fontweight="bold")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()

import matplotlib.pyplot as plt

# Example dataset: Students' scores
scores = [45, 56, 67, 68, 70, 72, 74, 75, 76, 77, 78, 80, 82, 84, 85, 88, 90, 91, 92, 95]

# Histogram
plt.figure(figsize=(8,6))
plt.hist(scores, bins=6, color="skyblue", edgecolor="black")

# Add labels and title
plt.xlabel("Score Range", fontsize=12)
plt.ylabel("Frequency", fontsize=12)
plt.title("Histogram of Students' Scores", fontsize=14, fontweight="bold")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

import matplotlib.pyplot as plt
import seaborn as sns

# Example dataset: Students' scores
scores = [45, 56, 67, 68, 70, 72, 74, 75, 76, 77, 78, 80, 82, 84, 85, 88, 90, 91, 92, 95]

# Density plot
plt.figure(figsize=(8,6))
sns.kdeplot(scores, fill=True, color="teal", linewidth=2, alpha=0.6)

# Add labels and title
plt.xlabel("Scores", fontsize=12)
plt.ylabel("Density", fontsize=12)
plt.title("Density Plot of Students' Scores", fontsize=14, fontweight="bold")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Example dataset
data = {
    "Subject": ["Math"]*8 + ["Science"]*8 + ["English"]*8,
    "Score": [78, 85, 92, 88, 74, 95, 67, 80,
              56, 62, 75, 71, 68, 74, 70, 65,
              88, 91, 84, 79, 77, 82, 86, 90]
}
df = pd.DataFrame(data)

# Box plot
plt.figure(figsize=(8,6))
sns.boxplot(x="Subject", y="Score", data=df, palette="Set2")

# Add labels and title
plt.xlabel("Subjects", fontsize=12)
plt.ylabel("Scores", fontsize=12)
plt.title("Box Plot of Students' Scores by Subject", fontsize=14, fontweight="bold")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()

import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

# Example dataset: Students' scores
scores = [45, 56, 67, 68, 70, 72, 74, 75, 76, 77, 78, 80, 82, 84, 85, 88, 90, 91, 92, 95]

# Q-Q plot
plt.figure(figsize=(7,6))
stats.probplot(scores, dist="norm", plot=plt)

# Add title
plt.title("Q-Q Plot of Students' Scores", fontsize=14, fontweight="bold")
plt.show()

import matplotlib.pyplot as plt

# Example dataset
hours_studied = [1, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10]
exam_scores = [40, 42, 45, 50, 52, 55, 60, 65, 70, 78, 82, 88, 95]

# Scatter plot
plt.figure(figsize=(8,6))
plt.scatter(hours_studied, exam_scores, color="teal", s=80, alpha=0.7, edgecolor="black")

# Add labels and title
plt.xlabel("Hours Studied", fontsize=12)
plt.ylabel("Exam Score", fontsize=12)
plt.title("Scatter Plot: Hours Studied vs Exam Scores", fontsize=14, fontweight="bold")
plt.grid(True, linestyle="--", alpha=0.6)
plt.show()

import seaborn as sns
import pandas as pd

# Example dataset
data = {
    "Hours_Studied": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Attendance": [50, 55, 60, 62, 65, 68, 72, 75, 78, 80],
    "Exam_Score": [40, 45, 48, 55, 60, 65, 70, 78, 85, 92]
}
df = pd.DataFrame(data)

# Pairs plot
sns.pairplot(df)
plt.show()

import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.graphics.factorplots import interaction_plot

# Example dataset
study_hours = [2, 4, 6, 8, 2, 4, 6, 8]
teaching_method = ["Traditional", "Traditional", "Traditional", "Traditional",
                   "Modern", "Modern", "Modern", "Modern"]
exam_scores = [45, 55, 65, 70, 50, 65, 80, 90]

# Interaction plot
plt.figure(figsize=(8,6))
interaction_plot(study_hours, teaching_method, exam_scores,
                 colors=["red", "blue"], markers=["D", "^"], ms=10)

plt.xlabel("Study Hours", fontsize=12)
plt.ylabel("Exam Scores", fontsize=12)
plt.title("Interaction Plot: Study Hours vs Teaching Method", fontsize=14, fontweight="bold")
plt.show()

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

# Example dataset
data = {
    "Hours_Studied": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    "Attendance": [60, 65, 67, 70, 72, 74, 76, 78, 80, 82],
    "Assignments": [55, 58, 60, 65, 68, 70, 73, 75, 77, 80],
    "Exam_Score": [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]
}
df = pd.DataFrame(data)

# Compute correlation matrix
corr = df.corr()

# Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm", center=0, linewidths=0.5)

plt.title("Correlation Heatmap of Student Performance", fontsize=14, fontweight="bold")
plt.show()

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D   # ✅ Corrected import
import pandas as pd

# Example dataset
data = {
    "Hours_Studied": [2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    "Attendance": [60, 65, 67, 70, 72, 74, 76, 78, 80, 82],
    "Exam_Score": [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]
}
df = pd.DataFrame(data)

# 3D Scatter Plot
fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection="3d")

ax.scatter(df["Hours_Studied"], df["Attendance"], df["Exam_Score"], 
           c=df["Exam_Score"], cmap="viridis", s=80)

# Labels
ax.set_xlabel("Hours Studied")
ax.set_ylabel("Attendance (%)")
ax.set_zlabel("Exam Score")
ax.set_title("3D Scatter Plot: Study Hours, Attendance & Exam Score")

plt.show()

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

# Example data (Hours studied vs Attendance vs Exam Score)
hours = np.linspace(2, 11, 50)
attendance = np.linspace(60, 82, 50)
H, A = np.meshgrid(hours, attendance)

# Simple model for exam score (example function)
Score = 2.5 * H + 0.8 * A - 120  

# Plotting the 3D Surface
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection="3d")

surf = ax.plot_surface(H, A, Score, cmap="viridis", edgecolor="none", alpha=0.8)

# Labels
ax.set_xlabel("Hours Studied")
ax.set_ylabel("Attendance (%)")
ax.set_zlabel("Exam Score")
ax.set_title("3D Surface Plot: Study Hours, Attendance & Exam Score")

# Color bar
fig.colorbar(surf, shrink=0.5, aspect=5)

plt.show()
