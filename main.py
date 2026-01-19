import nltk
import re
import string
# Download necessary NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#input text
text = ("Hi! My name is Thy Thy. I am 20 years old. I study Engish Linguistics @Huflit and love NLP, AI & Data. Contact me via email: nthyngoc12@gmail.com! Skills include Python, NLTK, teamwork, creativity #Growth$2026")
print("Original Text:\n", text)
print("\n")

#Tokenization
tokens = word_tokenize(text)
print("Tokens:\n", tokens)
print("\n")

#Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("Lowercased Tokens:\n", lower_tokens)
print("\n")

#Stopword Removal
stop_words = set(stopwords.words('english'))
filtered_tokens = [token for token in lower_tokens if token not in stop_words]
print("Tokens after Stopword Removal:\n", filtered_tokens)
print("\n")

#Punctuation Removal
punctuation_removed_tokens = [token for token in filtered_tokens if token not in string.punctuation]
print("Tokens after Punctuation Removal:\n", punctuation_removed_tokens)
print("\n")

#Stemming
stemmer = PorterStemmer()
stemmed_tokens = [stemmer.stem(token) for token in punctuation_removed_tokens]
print("Stemmed Tokens:\n", stemmed_tokens)
print("\n")

#Lemmatization
lemmatizer = WordNetLemmatizer()
lemmatized_tokens = [lemmatizer.lemmatize(token) for token in punctuation_removed_tokens]
print("Lemmatized Tokens:\n", lemmatized_tokens)
print("\n")

#Text Normalization 
def normalize_text(text):
    # Lowercasing
    text = text.lower()
    # Remove punctuation
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    # Tokenization
    tokens = word_tokenize(text)
    # Stopword Removal
    tokens = [token for token in tokens if token not in stop_words]
    # Lemmatization
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    return tokens
normalized_tokens = normalize_text(text)
print("Normalized Tokens:\n", normalized_tokens)
print("\n")

#Regex for Email Extraction
email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
emails = re.findall(email_pattern, text)
print("Extracted Emails:\n", emails)
print("\n")

#Regex for Name Extraction 
name_pattern = r'\b[A-Z][a-z]+ [A-Z][a-z]+\b'
names = re.findall(name_pattern, text)
print("Extracted Names:\n", names)
print("\n")

#Regex for Age Extraction
age_pattern = r'\b\d{1,3} years old\b'
ages = re.findall(age_pattern, text)
print("Extracted Ages:\n", ages)
print("\n")

#Regex for Skills Extraction
skills_pattern = r'\b(Python|NLTK|teamwork|creativity)\b'
skills = re.findall(skills_pattern, text)
print("Extracted Skills:\n", skills)
print("\n")

