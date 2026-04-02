import os
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

# Read files
student_files = [doc for doc in os.listdir() if doc.endswith('.txt') and doc != "requirements.txt"]
student_notes = [clean_text(open(_file, encoding='utf-8').read())
                 for _file in student_files]

# TF-IDF Vectorization
def vectorize(texts):
    return TfidfVectorizer(stop_words='english').fit_transform(texts).toarray()

# Cosine similarity
def similarity(doc1, doc2):
    return cosine_similarity([doc1], [doc2])[0][0]

vectors = vectorize(student_notes)
s_vectors = list(zip(student_files, vectors))

# Plagiarism check
PLAGIARISM_THRESHOLD = 0.7

def check_plagiarism():
    results = []
    for i in range(len(s_vectors)):
        for j in range(i+1, len(s_vectors)):
            file_a, vector_a = s_vectors[i]
            file_b, vector_b = s_vectors[j]
            score = similarity(vector_a, vector_b)
            results.append((file_a, file_b, score))
    return results

# Print results
for file_a, file_b, score in check_plagiarism():
    percentage = score * 100
    if score >= PLAGIARISM_THRESHOLD:
        print(f"Plagiarism detected: {file_a} vs {file_b} = {percentage:.2f}%")
    else:
        print(f"{file_a} vs {file_b} = {percentage:.2f}%")