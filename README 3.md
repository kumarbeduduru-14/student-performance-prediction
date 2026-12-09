# Student Performance Prediction

A beginner-friendly AIML mini project that predicts a student's final exam score using **Linear Regression**.

## Features
- Takes daily study hours and previous exam score as input.
- Predicts an estimated final score out of 100.
- Displays basic model evaluation metrics (MAE and R²).
- Includes a small sample CSV dataset.

## Technologies
- Python
- Pandas
- Scikit-learn
- Streamlit

## Run the project on Windows

1. Install Python 3.10 or later.
2. Extract this ZIP file.
3. Open the extracted `Student_Performance_Prediction` folder in VS Code.
4. Open Terminal in VS Code (`Terminal` → `New Terminal`).
5. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

6. Activate it:

   ```bash
   venv\\Scripts\\activate
   ```

7. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

8. Start the application:

   ```bash
   streamlit run app.py
   ```

9. The app opens in your browser. Enter the values and click **Predict final score**.

## Machine Learning workflow
1. Load the CSV dataset using Pandas.
2. Select `study_hours` and `previous_score` as input features.
3. Select `final_score` as the target.
4. Split the data into training and testing sets.
5. Train a Linear Regression model.
6. Evaluate it using MAE and R².
7. Use the trained model to predict a new score.

## Dataset note
`student_data.csv` is a small synthetic sample dataset created for learning and demonstration. It is not real student data and should not be used for actual academic decisions.

## GitHub upload
Create a new public repository, for example `student-performance-prediction`, then upload the project files. Do not upload the `venv` folder.
