# Project: Mini Data Pipeline
## 📖 Overview:
This project is a small data pipeline built using pure Python and the built-in CSV library.
The goal was to understand how real data pipelines work internally instead of directly using pandas or other high-level tools.

The pipeline takes a raw CSV file, cleans the data, processes it using business rules, generates analysis, and exports cleaned data along with charts.

## 🎯 What This Pipeline Does?
The pipeline performs the following steps:
### 1. Extract
- Reads CSV file
- Converts rows into dictionary format
### 2. Clean
- Removes rows with missing important values
- Converts string numbers to integers
- Fixes negative age values (makes them positive)
- Removes unwanted spaces from text fields
### 3. Process (Transformation)
- Generates grade based on marks
- Creates age group category
- Adds pass/fail flag
### 4. Analyze
- Calculates average marks
- Calculates pass percentage
- Creates grade distribution
- Creates age group distribution
### 5. Export
- Cleaned CSV file
- Processed CSV file
- Chart image (PNG)

## 🧠 Why I Built This?
Most beginner projects directly use pandas.
but I wanted to understand:
How data cleaning actually works?
How ETL pipelines are structured?
How production pipelines handle bad data safely?
This project helped me understand data flow step by step.

## 🛠 Tech & Tools Used:
* Python
* CSV Module
* Matplotlib
* Git & Github
* VS code

## 🚀 Future Improvements:
Config-based schema rules, 
Logging system, 
Database integration, 
Folder auto-processing

## Conclusion:
\This project helped me understand how real data pipelines work behind the scenes. Instead of relying on high-level libraries, I focused on building each stage step by step — extraction, cleaning, transformation, analysis, and output generation.

Through this project, I learned how to handle messy real-world data, apply business rules, and design modular, reusable pipeline components. This gave me a strong foundation in data processing logic and ETL-style workflow design.
