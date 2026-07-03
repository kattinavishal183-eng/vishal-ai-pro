import joblib

# Load trained model
model = joblib.load("model.pkl")

print("========== AI Student Performance Prediction ==========")

hours = float(input("Enter Hours Studied: "))
attendance = float(input("Enter Attendance (%): "))
previous_marks = float(input("Enter Previous Marks: "))

prediction = model.predict([[hours, attendance, previous_marks]])

print("\nPrediction Result")

if prediction[0] == 1:
    print("✅ Good Performance (PASS)")
else:
    print("❌ Poor Performance (FAIL)")