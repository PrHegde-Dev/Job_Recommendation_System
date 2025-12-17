# AI Resume Analyzer & Job Recommendation System 🚀

An intelligent tool that extracts skills from resumes, predicts suitable job roles using Machine Learning, and offers job recommendations. Built with Python, Streamlit, and Scikit-learn.

> **⚠️ Note regarding AI Features:**  
> The **Generative AI Feedback** module (Resume Review & Skill Gap Analysis) is currently a **Work in Progress (WIP)**. The integration is being optimized, and users may experience interruptions or unavailability in that specific section. The core Resume Analysis and Role Prediction features are fully functional.

## 📌 Features
- **📄 Resume Parsing**: Extracts text from uploaded PDF resumes.
- **🛠️ Skill Extraction**: Identifies technical skills (Python, SQL, Machine Learning, etc.) using NLP techniques.
- **🎯 Role Prediction**: Uses a Machine Learning model (KNN Classifier) to predict the most suitable job role based on skills.
- **💼 Job Recommendations**: Suggests specific job titles based on the predicted role.
- **🤖 AI Feedback (WIP)**: Experimental feature for personalized resume critiques.

## 🛠️ Tech Stack
- **Language**: Python
- **Frontend**: Streamlit
- **ML Libraries**: Scikit-learn, Pandas, NumPy
- **NLP**: Regex, TF-IDF
- **GenAI**: Groq API (Integration in progress)

## 🚀 Installation & Usage

1. **Clone the Repository**
   ```bash
   git clone https://github.com/PrHegde-Dev/Job_Recommendation_System.git
   cd Job_Recommendation_System
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   streamlit run app.py
   ```

4. **Upload a Resume**: Upload your CV in PDF format to see the analysis!

## 📂 Project Structure
- `app.py`: Main Streamlit application.
- `model.py`: ML model training and prediction logic.
- `utils.py`: Helper functions for PDF parsing and cleaning.
- `genai.py`: Logic for AI feedback (Currently under development).

---
*Created by [Pratham Prashant Hegde](https://github.com/PrHegde-Dev)*
