import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords
nltk.download('stopwords')
nltk.download('punkt')

def stem_tokens(tokens):
    ps=PorterStemmer()
    stemmed = [ps.stem(token) for token in tokens]
    return stemmed

def tokenize_file(file_name):
    with open(file_name, 'r') as file:
        text = file.read()
        tokens = word_tokenize(text)
        return tokens
    
def stopword_removal(tokens, stopwords):
    filtered_tokens = [token for token in tokens if token.lower() not in stopwords]
    return filtered_tokens
LFile={"student_records.txt": None,"course_catalog.txt":None,"faculty_guide.txt":None ,"lab_schedule.txt":None}
stopwords = stopwords.words('english')

def search_token_in_files(token, LFile):
    count=0
    for file,content in LFile.items():
        if token in content:
            print(f"Token '{token}' found in file: {file}")
            count+=1
    if count == 0:
        print(f"Token '{token}' not found in any file.")
for file_name in LFile:
    tokens = tokenize_file(file_name)
    stemmed_tokens = stem_tokens(tokens)
    filtered_tokens = stopword_removal(stemmed_tokens, stopwords)
    LFile[file_name] = filtered_tokens

print ("Hi, ueser! Welcome to the Token Search System.")
token = input("Please enter the token you want to search for: ")
SToken=str(stem_tokens([token.lower()])[0])
search_token_in_files(SToken, LFile)
