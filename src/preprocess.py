import pandas as pd
import os

def main():
    # Input and output paths
    input_path = "data/raw/loan_data.csv"
    output_path = "data/processed/processed_data.csv"

    # Create processed folder if missing
    os.makedirs("data/processed", exist_ok=True)

    # Load raw data
    df = pd.read_csv(input_path)

    # Basic cleaning
    df = df.dropna()  # remove missing values

    # Convert categorical columns to numbers
    if 'Gender' in df.columns:
        df['Gender'] = df['Gender'].map({'Male': 1, 'Female': 0})

    # Save processed data
    df.to_csv(output_path, index=False)
    print("Processing complete. Saved to:", output_path)


if __name__ == "__main__":
    main()
