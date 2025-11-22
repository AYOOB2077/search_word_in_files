import tkinter as tk
from tkinter import scrolledtext
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords

# تحميل مكتبات NLTK
nltk.download('stopwords')
nltk.download('punkt')
# --- دوال المعالجة ---
def stem_tokens(tokens):
    ps = PorterStemmer()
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

LFile = {
    "student_records.txt": None, 
    "course_catalog.txt": None, 
    "faculty_guide.txt": None, 
    "lab_schedule.txt": None
}
stopwords = stopwords.words('english')

for file_name in LFile:
    tokens = tokenize_file(file_name)
    stemmed_tokens = stem_tokens(tokens)
    stopword_for_tokens = stopword_removal(stemmed_tokens, stopwords)
    LFile[file_name] = stopword_for_tokens

def search_token_in_gui():
    token = entry_token.get()
    
    text_area.delete(1.0, tk.END)
    
    if not token:
        text_area.insert(tk.END, "Please enter a token.\n")
        return

    SToken = str(stem_tokens([token.lower()])[0])
    
    text_area.insert(tk.END, f"Searching for stem: '{SToken}'\n")
    text_area.insert(tk.END, "-"*30 + "\n")
    
    count = 0
    for file, content in LFile.items():
        if SToken in content:
            text_area.insert(tk.END, f"Token '{SToken}' found in file: {file}\n")
            count += 1
            
    if count == 0:
        text_area.insert(tk.END, f"Token '{SToken}' not found in any file.\n")

root = tk.Tk()
root.title("Token Search System")
root.geometry("500x400")

label = tk.Label(root, text="Hi, user! Welcome to the Token Search System.", font=("Arial", 12))
label.pack(pady=10)

entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)

lbl_input = tk.Label(entry_frame, text="Enter Token:")
lbl_input.pack(side=tk.LEFT, padx=5)

entry_token = tk.Entry(entry_frame, font=("Arial", 12))
entry_token.pack(side=tk.LEFT, padx=5)

btn_search = tk.Button(root, text="Search", command=search_token_in_gui, bg="lightblue", width=15)
btn_search.pack(pady=10)

text_area = scrolledtext.ScrolledText(root, width=50, height=15, font=("Courier", 10))
text_area.pack(padx=10, pady=10)

root.mainloop()