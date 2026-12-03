# ML Insight – Student Performance Prediction System

ML Insight is a machine-learning-based web application that estimates a student's final academic grade using their previous academic performance and other study-related information.

The application uses a trained Random Forest regression model and provides an interactive interface built with Streamlit.

## Live Demo

Try the application here: 
https://ml-insight-app.streamlit.app/

## Features

- Predicts a student's estimated final grade.
- Accepts previous academic grades (G1 and G2).
- Considers weekly study time and number of absences.
- Displays an interpretation of the predicted grade.
- Provides an interactive web interface.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## Machine Learning

The project uses the UCI Student Performance dataset.

The following features are used:

- G1 – First period grade
- G2 – Second period grade
- Studytime – Weekly study-time category
- Absences – Number of school absences

The target variable is G3, representing the final grade.

A Random Forest Regressor was trained and tuned to make predictions.

## Model Evaluation

The tuned model achieved the following results on the held-out test set:

| Metric | Result |
|---|---:|
| MAE | 1.11 |
| RMSE | 1.77 |
| R² Score | 0.8468 |

These results describe performance on the project's test split and do not guarantee accuracy on new students.

## Installation and Usage

1. Clone or download this repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Run the Streamlit application:

   `streamlit run app.py`

4. Open the local URL displayed in your terminal.

## Dataset

UCI Student Performance Dataset:

https://archive.ics.uci.edu/dataset/320/student+performance

## Application Preview

### Home Screen
![ML Insight Home Screen](screenshots/image.png)

### Prediction Result
![ML Insight Prediction Result](screenshots/2nd.png)

## Limitations

This project is an educational machine learning application. Predictions are estimates based on historical data and should not be used as guaranteed academic outcomes or for consequential decisions.

## Author

A Computer Science student learning and building projects in Machine Learning and Python.