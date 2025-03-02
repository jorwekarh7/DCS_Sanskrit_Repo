import pandas as pd
import os
import matplotlib.pyplot as plt

# Corrected Absolute Path
file_path = r"E:\Sanskrita\Data\DCS_Digital_Corpus_of_Sanskrit_Prof_Hellwig\dcs\data\conllu\lookup\dictionary.csv"

# Verify if the file exists
if not os.path.exists(file_path):
    print(f"❌ File not found at: {file_path}")
else:
    print(f"✅ File found at: {file_path}")

    try:
        # Load the dataset with tab delimiter & explicit data types
        df = pd.read_csv(
            file_path, 
            delimiter="\t", 
            encoding="utf-8", 
            dtype={"id": str},  # Force ID to be a string
            low_memory=False,   # Avoid memory-related warnings
            on_bad_lines="skip"
        )

        # Display first few rows
        #print("🔹 First 5 rows of the dataset:")
        #print(df.head())

        # Display dataset info
        #print("\n🔹 Dataset Info:")
        #print(df.info())

        #print(df.isnull().sum())  # Shows how many missing values per column

        #print(df["word"].value_counts().head(10))  # Shows top 10 words

        df["word"].value_counts().head(20).plot(kind="bar", figsize=(10,5), title="Top 20 Most Common Sanskrit Words")
        plt.show()
        
        



    except Exception as e:
        print(f"❌ An error occurred: {e}")
