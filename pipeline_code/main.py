from extract import extract_csv
from clean import clean_data
from process import process_data
from analyze import analyze_data
from export_csv import export_csv
from visualize import generate_charts



def run_pipeline(input_file):

    raw = extract_csv(input_file)
    cleaned = clean_data(raw)
    processed = process_data(cleaned)
    analysis = analyze_data(processed)

    export_csv("output/cleaned_students.csv", cleaned)
    export_csv("output/processed_students.csv", processed)

    generate_charts(analysis)

    print("Pipeline completed successfully.")


if __name__ == "__main__":

    user_file = input("Enter CSV file path: ")
    run_pipeline(user_file)

