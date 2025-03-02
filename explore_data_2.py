import os
import pandas as pd
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Define the paths to the Sanskrit and translation files
sanskrit_folder = "E:/Sanskrita/Data/DCS_Digital_Corpus_of_Sanskrit_Prof_Hellwig/texts/latyayanashrautasutra/split/"
translation_folder = "E:/Sanskrita/Data/DCS_Digital_Corpus_of_Sanskrit_Prof_Hellwig/translations/"

# Function to read file content
def read_file(filepath):
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return file.read().replace("\n", " ")  # Read file and remove newlines
    except Exception as e:
        return ""

# Get list of files
sanskrit_files = [f for f in os.listdir(sanskrit_folder) if f.endswith(".txt")]
translation_files = [f for f in os.listdir(translation_folder) if f.endswith(".txt")]

# Read file contents
sanskrit_texts = [read_file(os.path.join(sanskrit_folder, f)) for f in sanskrit_files]
translation_texts = [read_file(os.path.join(translation_folder, f)) for f in translation_files]

# Compute similarity using TF-IDF Vectorizer
vectorizer = TfidfVectorizer().fit_transform(sanskrit_texts + translation_texts)
cosine_sim = cosine_similarity(vectorizer[:len(sanskrit_files)], vectorizer[len(sanskrit_files):])

# Create a DataFrame to store results
alignment_results = []
for i, sanskrit_file in enumerate(sanskrit_files):
    best_match_index = cosine_sim[i].argmax()  # Find the best matching translation file
    best_match_score = cosine_sim[i][best_match_index]
    best_match_file = translation_files[best_match_index]
    alignment_results.append([sanskrit_file, best_match_file, best_match_score])

# Convert list to DataFrame before saving
alignment_df = pd.DataFrame(alignment_results, columns=["Sanskrit File", "Best Matched Translation File", "Similarity Score"])
alignment_df.to_csv("alignment_results.csv", index=False, encoding="utf-8")

print("✅ Filename comparison saved to alignment_results.csv")
