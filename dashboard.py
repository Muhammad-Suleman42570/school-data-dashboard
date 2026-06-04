import pandas as pd
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import matplotlib.pyplot as plt
import seaborn as sns

password = quote_plus("Nemo_p@ni10122003")
db_url = f"postgresql://postgres:{password}@localhost/school_db"
engine = create_engine(db_url)
mock_students = [
    {"name": "Ahmed", "city": "Karachi", "marks": 85},
    {"name": "Zainab", "city": "Lahore", "marks": 92},
    {"name": "Bilal", "city": "Islamabad", "marks": 45},  # Fail student for testing
    {"name": "Ayesha", "city": "Peshawar", "marks": 78},
    {"name": "Hamza", "city": "Rawalpindi", "marks": 63},
    {"name": "Sana", "city": "Karachi", "marks": 55},
    {"name": "Ali", "city": "Lahore", "marks": 38},  # Fail student
    {"name": "Mariam", "city": "Islamabad", "marks": 89},
    {"name": "Mustafa", "city": "Faisalabad", "marks": 72},
    {"name": "Hania", "city": "Multan", "marks": 95},
    {"name": "Usman", "city": "Quetta", "marks": 48},  # Fail student
    {"name": "Zoya", "city": "Sialkot", "marks": 81},
    {"name": "Fahad", "city": "Karachi", "marks": 67},
    {"name": "Laiba", "city": "Lahore", "marks": 74},
    {"name": "Asad", "city": "Islamabad", "marks": 59},
    {"name": "Rida", "city": "Gujranwala", "marks": 91},
    {"name": "Tariq", "city": "Peshawar", "marks": 34},  # Fail student
    {"name": "Mahnoor", "city": "Hyderabad", "marks": 88},
    {"name": "Saad", "city": "Karachi", "marks": 70},
    {"name": "Amna", "city": "Lahore", "marks": 61},
]
with engine.connect() as session:
    for students in mock_students:
        session.execute(
            text(
                f"""INSERT INTO "Students" (name, city, marks) VALUES ('{students['name']}',
            '{students['city']}', {students['marks']})"""
            )
        )
    session.commit()

query = """SELECT name, city, marks FROM "Students" 
"""
df = pd.read_sql(query, engine)
print("Sucessfully Data loaded")
print(df.head())

total_students = len(df)

avg_marks = df["marks"].mean()
highest_marks = df["marks"].max()
top_student_row = df[df["marks"] == highest_marks].iloc[0]
top_student_name = top_student_row["name"]

failed_df = df[df["marks"] < 50]
total_failed = len(failed_df)

pass_rate = ((total_students - total_failed) / total_students) * 100
print("\n---Pandas Analysis Done---")
print(
    f"Total:{total_students} | Average Marks: {avg_marks:.2f} | Highest Marks: {highest_marks} | Top Student: {top_student_name} | Failed Students: {total_failed}"
)
# V=Bar chart for marks comparison
fig, axes = plt.subplots(1, 3, figsize=(18, 5))
sns.set_theme(style="whitegrid")
sns.barplot(x="city", y="marks", data=df, ax=axes[0], palette="Blues_r")
axes[0].set_title("Student marks comparison")
axes[0].tick_params(axis="x", rotation=45)
# pie chart for city distribution
city_counts = df["city"].value_counts()
axes[1].pie(
    city_counts,
    labels=city_counts.index,
    autopct="%1.1f%%",
    colors=sns.color_palette("pastel"),
)
# Hearmap for marks distribution
heatmap_data = df.set_index("name")[["marks"]]
sns.heatmap(heatmap_data, annot=True, cmap="YlGnBu", cbar=True, ax=axes[2])
axes[2].set_title("Marks Heatmap")
plt.tight_layout()
plt.show()
print("\n")
print("=============================")
print("        Student PERFORMANCE DASHBOARD         ")
print("=============================")

print(f"Total students: {total_students}")
print(f"Average marks: {avg_marks:.2f}")
print(f"Highest marks: {highest_marks}")
print(f"Top student: {top_student_name}")
print(f"Failed students: {total_failed}")
print("=============================")
print("        DASHBOARD GENERATED Successfully       ")
print("=============================")
