##Plagiarism Detection System Using Python##

##Overview

This project is a plagiarism detection system developed using Python. The system compares multiple text documents and calculates the similarity between them using TF-IDF (Term Frequency–Inverse Document Frequency) and Cosine Similarity. If the similarity between two documents exceeds a predefined threshold, the system flags it as possible plagiarism.

##Objectives
1. To detect similarity between text documents
2. To identify potential plagiarism cases
3. To apply Natural Language Processing (NLP) techniques
4. To use TF-IDF and Cosine Similarity algorithms

##Technologies Used
Python
Scikit-learn
NumPy
TF-IDF Vectorizer
Cosine Similarity

##How the System Works
The system reads all .txt files in the project folder.
The text is preprocessed (converted to lowercase and punctuation removed).
The text is converted into numerical vectors using TF-IDF.
Cosine similarity is calculated between document vectors.
If similarity is above 70%, plagiarism is detected.

##Project Structure

Plagiarism-checker-Python-master/
│
├── app.py
├── fatma.txt
├── john.txt
├── juma.txt
├── requirements.txt
├── README.md
└── pictures/

##Installation

Open terminal in the project folder and run:
    python -m pip install -r requirements.txt

##How to Run

1. Run the following command in the terminal:
2. python app.py

##Example Output

fatma.txt vs john.txt = 7.19%
fatma.txt vs juma.txt = 7.19%
john.txt vs juma.txt = 51.73%

##Similarity Interpretation

0% – 30% → No plagiarism
30% – 70% → Suspicious
70% – 100% → High plagiarism

##Limitations
Cannot detect paraphrasing
Only works with .txt files
Does not compare documents with internet sources
Accuracy depends on text preprocessing
Future Improvements
Detect paraphrasing using AI models
Add graphical user interface (GUI)
Upload PDF/DOCX files
Highlight plagiarized sentences
Export results to CSV
Conclusion

This project demonstrates how plagiarism detection can be performed using Natural Language Processing techniques. TF-IDF and Cosine Similarity were used to measure similarity between documents, and the system successfully identified similar documents.