# 🩺 Breast Cancer Prediction App

A simple end-to-end machine learning application built using
**FastAPI**, **Streamlit**, and **scikit-learn**.\
The model predicts whether a breast tumor is **benign (non-cancerous)**
or **malignant (cancerous)** using the first 10 features from the Breast
Cancer Wisconsin dataset.

##  Features

-   Streamlit UI for uploading JSON inputs\
-   FastAPI backend with Pydantic validation\
-   Random Forest model trained on breast cancer data\
-   Clean prediction result card with diagnosis, meaning, and
    confidence\
-   End-to-end ML pipeline


##  Installation

    python -m venv fastapi_streamlit_env
    fastapi_streamlit_env\Scripts\activate
    pip install fastapi uvicorn streamlit scikit-learn numpy pandas pydantic

##  Model Training

    python src/train.py

##  Run Backend

    uvicorn main:app --reload

##  Run Streamlit

    streamlit run src/Dashboard.py

##  JSON Input Format

    {
      "input_test": {
        "mean_radius": 14.5,
        "mean_texture": 20.1,
        "mean_perimeter": 96.0,
        "mean_area": 680.0,
        "mean_smoothness": 0.095,
        "mean_compactness": 0.12,
        "mean_concavity": 0.10,
        "mean_concave_points": 0.06,
        "mean_symmetry": 0.18,
        "mean_fractal_dimension": 0.062
      }
    }

##  Output Example

    Diagnosis: loss
    Meaning: malignant (cancerous)
    Confidence: 0.71
![Sample Image](assets/image.png)
