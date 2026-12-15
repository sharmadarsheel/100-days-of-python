# ==========================================================
# UNIT 5: Matplotlib (Data Visualization / Plotting)
# ==========================================================
# Matplotlib's pyplot module (import matplotlib.pyplot as plt) is used to draw
# line graphs, bar charts, scatter plots, pie charts, and histograms.
import os
import matplotlib
matplotlib.use("Agg")  # Saves plots to files cleanly; remove this line if using plt.show() in GUI
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 35, 50]

# 1. Line Plot
plt.figure(figsize=(6, 4))
plt.plot(x, y, marker="o", color="blue", label="Progress")
plt.title("Study Hours vs Score")
plt.xlabel("Hours")
plt.ylabel("Score")
plt.legend()
plt.grid(True)

out_img = os.path.join(os.path.dirname(__file__), "sample_plot.png")
plt.savefig(out_img)
plt.close()
print("Saved line plot to:", out_img)

# Other common exam plot functions:
# plt.bar(categories, values)   -> Bar chart
# plt.scatter(x, y)             -> Scatter plot
# plt.hist(data, bins=5)        -> Histogram
# plt.pie(sizes, labels=labels) -> Pie chart
# plt.show()                    -> Displays plot window on screen

# Clean up sample image so repo stays tidy
if os.path.exists(out_img):
    os.remove(out_img)
