import pandas as pd
import numpy as np
from pathlib import Path
from IPython.display import display
import matplotlib.pyplot
matplotlib.use("QtAgg")
import matplotlib.pyplot as mat

df = pd.read_csv(Path(__file__).with_name("exam_scores.csv"))

print(df.shape)
display(df.head())
print(df.dtypes)
print(df.isna().sum())

numeric_cols = df.select_dtypes(include="number").columns

for col in numeric_cols:
    print("\n", col)
    print("Mean:", df[col].mean())
    print("Median:", df[col].median())
    print("Standard Deviation:", df[col].std())
    print("IQR:", df[col].quantile(0.75) - df[col].quantile(0.25))

# - Study hours: The mean is 10.80 hours and the median is 9.15 hours, indicating that a few students with very high study hours pull the mean upward. 
#   Therefore, the median is the better representation of a typical study time.
# - Attendance: The mean is 82.88% and the median is 83%, which are nearly equal. 
#   This suggests little skewness, so either the mean or median can be used, although the median is more robust.
# - Commute time: The mean is 35.51 minutes, compared with a median of 29 minutes.
#   The higher mean suggests right-skewness caused by longer commutes. Thus, the median should be reported along with the IQR.
# - Midterm score: The mean is 50.87 and the median is 51, showing that the distribution is fairly symmetric.
#   Both are appropriate measures of center, so I recommend reporting the mean and standard deviation, as well as the median and IQR.
# - Final score: The mean is 51.08 and the median is 51, again indicating that the values are roughly symmetric. The median and IQR provide robust summaries, so they should be included alongside the mean and standard deviation if possible.
# Overall, each variable should be reported with both a measure of center and a measure of spread. In particular, the median and IQR are preferable when a distribution is skewed or contains extreme values.

def iqr_outliers(data, column):
    q1 = data[column].quantile(0.25)
    q3 = data[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    flagged = data[(data[column] < lower) | (data[column] > upper)]
    print(f"\n{column}: Q1={q1:.2f}, Q3={q3:.2f}, IQR={iqr:.2f}")
    print(f"Lower fence={lower:.2f}, upper fence={upper:.2f}")
    print("Number flagged:", len(flagged))
    return flagged[["student_id", "section", column]]

commute_outliers = iqr_outliers(df, "commute_minutes")
final_outliers = iqr_outliers(df, "final_score")

print("\nCommute-time outliers:")
display(commute_outliers.sort_values("commute_minutes"))
print("\nFinal-score outliers:")
display(final_outliers.sort_values("final_score"))

# - Commute time: The IQR fences are −18.5 and 81.5 minutes. 
#   Fifteen values between 82 and 260 minutes fall outside these fences. 
#   Although unusually long commutes are possible, the values of 215 and 260 minutes should be checked. 
#   However, the dataset does not provide enough evidence to determine whether they are valid or incorrect, 
#   so they should be classified as "unknown" and "requiring verification".

# - Final score: The IQR fences are 16.5 and 84.5,
#   Eight scores fall outside this range: two scores of 0 and six scores between 85 and 96. 
#   The high scores could represent exceptional performance. The two zero scores may indicate missed exams, legitimate zeros, or data-entry errors. 
#   Because no data dictionary or exam records are available, the status of these values is "unknown".

for section in df["section"].unique():
    scores = df[df["section"] == section]["final_score"]

    print("\nSection:", section)
    print("Count:", scores.count())
    print("Median:", scores.median())
    print("Standard Deviation:", scores.std())
    print("IQR:", scores.quantile(0.75) - scores.quantile(0.25))

    
ax = df.boxplot(
    column="final_score",
    by="section",
    grid=False,
    figsize=(8, 5)
)

ax.set_title("Final exam scores overlap; Section C has the widest spread")
ax.figure.suptitle("")
ax.set_xlabel("Section")
ax.set_ylabel("Final score (out of 100)")
ax.figure.tight_layout()

ax.figure.savefig(
    Path(__file__).with_name("final_scores_by_section.png"),
    dpi=300,
    bbox_inches="tight"
)
#mat.show() #uncomment this if u have to see every graph while running 

# Finding: Each section contains 120 students. 
# The median final score is 51 for Section A, 50.5 for Section B, and 53 for Section C. 
# Section C has the greatest variability, with an IQR of 20.5 and a standard deviation of 16.57, compared with an IQR of 13.25 
# and standard deviation of 10.86 for Section A, and an IQR of 16.25 and standard deviation of 12.25 for Section B.
# The median scores are similar, and the distributions overlap substantially. 
# Therefore, there is no strong evidence of a large difference in typical final scores among the sections. 
# Section C does appear to have more variable results than the other sections.

study_corr = df["study_hours_per_week"].corr(df["final_score"])
print(f"Pearson correlation between study hours and final score: {study_corr:.3f}")

mat.figure(figsize=(8, 5))
mat.scatter(df["study_hours_per_week"], df["final_score"], alpha=0.65)
mat.title("Students reporting more study time tend to have higher final scores")
mat.xlabel("Study hours per week")
mat.ylabel("Final score (out of 100)")
mat.tight_layout()
mat.savefig(
    Path(__file__).with_name("study_hours_vs_final_score.png"),
    dpi=300,
    bbox_inches="tight"
)
#mat.show() #uncomment this if u have to see every graph while running 

# Finding: The overall Pearson correlation is approximately "0.371", 
# indicating a modest positive linear relationship between study hours and final scores. 
# On average, students who report more study hours tend to score higher, though there is considerable variation and study time alone does not predict a student’s final score.

attendance_bins = [0, 70, 85, 100]
attendance_labels = ["Low", "Medium", "High"]

df["attendance_band"] = pd.cut(
    df["attendance_pct"],
    bins=attendance_bins,
    labels=attendance_labels,
    include_lowest=True
)

for band in df["attendance_band"].unique():
    group = df[df["attendance_band"] == band]

    print("\nAttendance:", band)
    print("Count:", len(group))
    print("Study-Final Correlation:",
          group["study_hours_per_week"].corr(group["final_score"]))
    print("Average Study Hours:", group["study_hours_per_week"].mean())
    print("Average Final Score:", group["final_score"].mean())

correlations = []

for band in df["attendance_band"].unique():
    group = df[df["attendance_band"] == band]
    correlations.append(group["study_hours_per_week"].corr(group["final_score"]))

mat.figure(figsize=(8, 5))
mat.bar(df["attendance_band"].unique(), correlations)

mat.axhline(0, linewidth=0.8)
mat.title("Study-score correlation across attendance bands")
mat.xlabel("Attendance band")
mat.ylabel("Pearson correlation")
mat.tight_layout()
mat.savefig(
    Path(__file__).with_name("correlation_by_attendance.png"),
    dpi=300,
    bbox_inches="tight"
)
#mat.show() #uncomment this if u have to see every graph while running 

mat.figure(figsize=(8, 5))
mat.hist(df["final_score"], bins=18, edgecolor="black")
mat.title("Final scores cluster around the low-50s, with a few unusual values")
mat.xlabel("Final score (out of 100)")
mat.ylabel("Number of students")
mat.tight_layout()
mat.savefig(
    Path(__file__).with_name("final_score_histogram.png"),
    dpi=300,
    bbox_inches="tight"
)
#mat.show() #uncomment this if u have to see every graph while running 