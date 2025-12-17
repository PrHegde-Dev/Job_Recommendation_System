import re
from pypdf import PdfReader

def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from an uploaded PDF file.
    """
    try:
        pdf_reader = PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def clean_text(text):
    """
    Cleans the extracted text by removing URLs, special characters, and extra whitespace.
    """
    text = re.sub(r'http\S+', '', text)  # remove URLs
    text = re.sub(r'\s+', ' ', text)  # remove extra whitespace
    text = re.sub(r'[^\w\s]', '', text)  # remove punctuation
    return text.lower()

def extract_skills(text):
    """
    Extracts skills from the text based on a predefined list using regex.
    """
    # A broad list of technical and soft skills
    skills_db = [
        'python', 'java', 'c++', 'c#', 'sql', 'html', 'css', 'javascript', 'typescript',
        'react', 'angular', 'vue', 'node.js', 'machine learning', 'deep learning', 'nlp',
        'pandas', 'numpy', 'scikit-learn', 'sklearn', 'matplotlib', 'seaborn',
        'tensorflow', 'pytorch', 'keras', 'aws', 'azure', 'gcp', 'docker', 'kubernetes',
        'git', 'github', 'gitlab', 'flask', 'django', 'fastapi', 'streamlit',
        'tableau', 'power bi', 'excel', 'spark', 'hadoop', 'big data',
        'communication', 'leadership', 'problem solving', 'project management',
        'agile', 'scrum', 'data analysis', 'generative ai', 'api', 'rest api'
    ]
    
    found_skills = []
    for skill in skills_db:
        # Use regex to find whole words only
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found_skills.append(skill)
            
    return list(set(found_skills))
