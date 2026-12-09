import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓")
st.title("🎓 Student Performance Prediction")
st.write("Predict a student's expected exam score using study hours and previous exam score.")

@st.cache_data
def load_data():
    return pd.read_csv("student_data.csv")

data = load_data()
X = data[["study_hours", "previous_score"]]
y = data["final_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

st.subheader("Enter student details")
study_hours = st.number_input("Daily study hours", min_value=0.0, max_value=16.0, value=3.0, step=0.5)
previous_score = st.number_input("Previous exam score", min_value=0.0, max_value=100.0, value=60.0, step=1.0)

if st.button("Predict final score"):
    result = model.predict(pd.DataFrame(
        [[study_hours, previous_score]],
        columns=["study_hours", "previous_score"]
    ))[0]
    result = max(0, min(100, result))
    st.success(f"Predicted final score: {result:.2f} / 100")

st.divider()
st.subheader("Model information")
col1, col2 = st.columns(2)
col1.metric("Mean Absolute Error", f"{mae:.2f}")
col2.metric("R² score", f"{r2:.2f}")
st.caption("This is an educational demo. Predictions are estimates, not guarantees.")
with st.expander("View sample dataset"):
    st.dataframe(data)
