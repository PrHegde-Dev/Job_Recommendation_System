import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline

def create_dummy_data():
    """
    Creates a synthetic dataset for training the model.
    """
    data = [
        ("python pandas numpy scikit-learn machine learning sql", "Data Scientist"),
        ("python machine learning deep learning tensorflow pytorch", "Data Scientist"),
        ("nlp computer vision generative ai python", "Data Scientist"),
        ("html css javascript react node.js", "Web Developer"),
        ("java spring boot sql angular", "Web Developer"),
        ("vue.js typescript firebase", "Web Developer"),
        ("sql excel tableau power bi python", "Data Analyst"),
        ("python pandas matplotlib seaborn sql", "Data Analyst"),
        ("r statistics data visualization sql", "Data Analyst"),
        ("aws docker kubernetes git python", "DevOps Engineer"),
        ("linux bash scripting aws jenkins", "DevOps Engineer"),
        ("terraform ansible ci/cd prometheus", "DevOps Engineer"),
        ("java c++ python problem solving", "Software Engineer"),
        ("c# .net sql azure", "Software Engineer"),
        ("data structures algorithms system design", "Software Engineer"),
        ("python django flask sql", "Python Developer"),
        ("python fastapi sqlalchemy", "Python Developer"),
    ]
    # Replicate data to have more samples for stability
    data = data * 10
    return pd.DataFrame(data, columns=["skills", "role"])

def train_model():
    """
    Trains a KNN classifier on the dummy data.
    """
    df = create_dummy_data()
    X = df['skills']
    y = df['role']
    
    # Create a pipeline with TF-IDF and KNN
    # KNN is suitable for finding 'closest' matches based on skill overlap
    model = make_pipeline(TfidfVectorizer(), KNeighborsClassifier(n_neighbors=5))
    model.fit(X, y)
    
    return model

def predict_role(model, skills_list):
    """
    Predicts the job role based on the provided list of skills.
    """
    if not skills_list:
        return "Unknown"
        
    skills_str = " ".join(skills_list)
    prediction = model.predict([skills_str])
    return prediction[0]

def get_job_recommendations(role):
    """
    Returns specific job titles based on the predicted role category.
    """
    recommendations = {
        "Data Scientist": ["Senior Data Scientist", "Machine Learning Engineer", "AI Researcher", "NLP Engineer"],
        "Web Developer": ["Frontend Developer", "Backend Developer", "Full Stack Developer", "UI/UX Engineer"],
        "Data Analyst": ["Business Analyst", "Product Analyst", "Junior Data Analyst", "Marketing Analyst"],
        "DevOps Engineer": ["Site Reliability Engineer", "Cloud Engineer", "Platform Engineer", "DevSecOps"],
        "Software Engineer": ["System Architect", "Tech Lead", "Software Developer", "Embedded Engineer"],
        "Python Developer": ["Backend Python Dev", "Django Developer", "Scripting Specialist"]
    }
    return recommendations.get(role, [])
