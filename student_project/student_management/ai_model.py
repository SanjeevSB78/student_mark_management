import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Dataset
data = {
    "Maths": [
        95, 88, 76, 67, 55, 91, 84, 73, 65, 50,
        49, 90, 100, 78, 82, 45, 100, 92, 70, 48,
        60, 75, 85, 98, 51, 47, 100, 66, 89, 52,
        95, 40, 80, 25, 70, 55, 30, 88, 90, 85
    ],

    "Science": [
        90, 92, 80, 69, 60, 95, 88, 74, 70, 50,
        95, 49, 100, 85, 40, 88, 48, 91, 72, 100,
        51, 80, 90, 99, 65, 55, 49, 67, 91, 52,
        90, 45, 75, 35, 72, 50, 28, 91, 95, 45
    ],

    "English": [
        88, 90, 78, 71, 65, 94, 82, 79, 68, 50,
        100, 100, 49, 80, 85, 90, 100, 48, 74, 78,
        53, 82, 87, 96, 55, 45, 100, 70, 89, 51,
        88, 35, 78, 30, 68, 60, 25, 85, 30, 88
    ],

    "Result": [
        "Pass", "Pass", "Pass", "Pass", "Pass",
        "Pass", "Pass", "Pass", "Pass", "Pass",

        "Fail", "Fail", "Fail", "Pass", "Fail",
        "Fail", "Fail", "Fail", "Pass", "Fail",

        "Pass", "Pass", "Pass", "Pass", "Pass",
        "Fail", "Fail", "Pass", "Pass", "Pass",

        "Pass", "Fail", "Pass", "Fail", "Pass",
        "Pass", "Fail", "Pass", "Fail", "Fail"
    ]
}

df = pd.DataFrame(data)

X = df[["Maths", "Science", "English"]]
y = df["Result"]

model = DecisionTreeClassifier()
model.fit(X, y)


def predict_result(maths, science, english):

    new_student = pd.DataFrame({
        "Maths": [maths],
        "Science": [science],
        "English": [english]
    })

    prediction = model.predict(new_student)

    return prediction[0]

