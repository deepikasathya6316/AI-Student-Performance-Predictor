# AI Student Performance Predictor

## 1. Project Overview
The AI Student Performance Predictor is a machine learning-based web application designed to predict students' expected examination scores by analyzing academic and lifestyle factors. It uses historical student performance data to identify patterns and estimate examination results.

## 2. Project Objective
The main objective is to develop an intelligent prediction system that estimates student academic performance based on study habits, attendance, previous examination scores, and sleep patterns. It also provides a facility to store and review previous predictions.

## 3. Problem Statement
Student academic performance can be influenced by several factors, making it important to understand the relationship between these factors and examination results. This project uses machine learning to analyze student data and predict expected examination scores. It also maintains prediction records for future reference.

## 4. Dataset Description
The project uses the Student Performance Factors dataset, which contains information about students and factors that may influence their examination performance.

**Selected input features:**
- Hours Studied
- Attendance
- Previous Scores
- Sleep Hours

**Target variable:**
- Exam Score

## 5. Data Preprocessing
The dataset is processed before training the machine learning model to improve data quality.

The preprocessing steps include:
- Checking for missing values.
- Filling missing numerical values using the median.
- Filling missing categorical values using the mode.
- Removing duplicate records.
- Saving the cleaned dataset for model training.

## 6. Exploratory Data Analysis (EDA)
Exploratory Data Analysis is performed to understand the dataset and identify relationships between student-related factors and examination scores.

Scatter plots are used to visualize:
- Study Hours vs Examination Scores.
- Attendance vs Examination Scores.

These visualizations help understand patterns in the dataset.

## 7. Machine Learning Algorithm
The project uses the **Random Forest Regression** algorithm from Scikit-learn to predict examination scores.

Random Forest Regression combines multiple decision trees to generate predictions based on the selected student input features.

## 8. Model Training and Evaluation
The cleaned dataset is divided into training and testing datasets. The Random Forest Regression model is trained using the training data and evaluated using the testing data.

The evaluation metrics include:

- **Mean Absolute Error (MAE):** Measures the average difference between actual and predicted scores.
- **R-squared (R²) Score:** Measures how well the model explains variations in examination scores.

The trained model is saved using Pickle and reused by the web application.

## 9. Web Application Development
An interactive web application is developed using Streamlit with a customized dark purple theme and user-friendly interface.

Users can enter the following details:

- Study Hours per Week.
- Attendance Percentage.
- Previous Examination Score.
- Daily Sleep Hours.

After entering the details, users can click the prediction button to generate an estimated examination score.

## 10. Prediction and Performance Classification
The trained machine learning model predicts the expected examination score based on the information entered by the user.

The application classifies the predicted score into three performance categories:

- **Excellent:** Score of 80 or above.
- **Good:** Score between 60 and 79.99.
- **Needs Improvement:** Score below 60.

The predicted score and corresponding performance category are displayed on the application.

## 11. Database Integration and Prediction History
SQLite database integration is implemented to store student prediction records permanently.

Whenever a user generates a prediction, the application automatically saves the following information:

- Study Hours.
- Attendance Percentage.
- Previous Examination Score.
- Daily Sleep Hours.
- Predicted Examination Score.
- Performance Category.
- Prediction Date and Time.

The stored records can be viewed through the Prediction History section of the application. This allows users to review previously generated predictions even after restarting the application.

## 12. CSV Export Functionality
The application provides a CSV download feature that allows users to export their prediction history.

Users can download previously stored prediction records as a CSV file for future reference, reporting, and further analysis.

## 13. Technologies Used
- **Python:** Main programming language.
- **Pandas:** Data manipulation and preprocessing.
- **NumPy:** Numerical operations.
- **Matplotlib:** Data visualization.
- **Scikit-learn:** Machine learning model development.
- **Random Forest Regressor:** Examination score prediction.
- **Streamlit:** Interactive web application development.
- **SQLite:** Storage and management of prediction history.
- **Pickle:** Saving and loading the trained machine learning model.
- **CSV:** Exporting prediction history.

## 14. Key Features
- Machine learning-based examination score prediction.
- Student academic and lifestyle factor analysis.
- Interactive Streamlit web interface.
- Customized dark purple application theme.
- Automatic prediction history storage.
- SQLite database integration.
- View previously saved predictions.
- Download prediction history as a CSV file.

## 15. Expected Benefits
- Helps analyze factors associated with student academic performance.
- Demonstrates the practical application of machine learning in education.
- Provides quick examination score estimates.
- Maintains previous prediction records for reference.
- Allows prediction data to be downloaded for further analysis.
- Provides a foundation for developing more advanced educational analytics systems.

## 16. Conclusion
The AI Student Performance Predictor demonstrates how Artificial Intelligence and Machine Learning can be applied to analyze student-related data and estimate examination performance.

By combining data preprocessing, exploratory data analysis, Random Forest Regression, and an interactive Streamlit application, the project provides a practical academic performance prediction system.

The integration of SQLite database storage, prediction history, and CSV export functionality further improves the application by allowing users to maintain and review prediction records. Overall, this project demonstrates the integration of machine learning, web development, and database management in a single application.


## Project Demonstration

Watch the project demonstration video:

[Click here to watch the AI Student Performance Predictor demo](https://drive.google.com/file/d/125fw-sDKElUMCm8G0UESTZlgE19A9W3p/view?usp=sharing)
