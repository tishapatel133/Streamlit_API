import json
import requests
import streamlit as st
from streamlit.logger import get_logger

# FastAPI backend endpoint
FASTAPI_BACKEND_ENDPOINT = "http://localhost:8000"

LOGGER = get_logger(__name__)

def run():

    st.set_page_config(
        page_title="Breast Cancer Prediction",
        page_icon="🩺",
        layout="wide"
    )

    
    with st.sidebar:

        # Backend health check
        try:
            backend_request = requests.get(FASTAPI_BACKEND_ENDPOINT)
            if backend_request.status_code == 200:
                st.success("Backend online ✅")
            else:
                st.warning("Backend seems unreachable 😭")
        except Exception as ce:
            LOGGER.error(ce)
            st.error("Backend offline 😱")

        st.info("Upload your JSON input file below")

        # File uploader
        test_input_file = st.file_uploader("Upload test prediction file", type=["json"])

        if test_input_file:
            st.write("Preview:")
            test_input_data = json.load(test_input_file)
            st.json(test_input_data)
            st.session_state["IS_JSON_FILE_AVAILABLE"] = True
        else:
            st.session_state["IS_JSON_FILE_AVAILABLE"] = False

        predict_button = st.button("Predict")

    
    st.write("# Breast Cancer Prediction 🩺")

    
    if predict_button:

        if st.session_state.get("IS_JSON_FILE_AVAILABLE", False):

            try:

                # Extract fields expected by FastAPI
                client_input = test_input_data["input_test"]

                result_container = st.empty()

                with st.spinner("Predicting..."):

                    predict_response = requests.post(
                        f"{FASTAPI_BACKEND_ENDPOINT}/predict",
                        json={"input_test": client_input}
                    )

                
                if predict_response.status_code == 200:

                    response_content = predict_response.json()
                    pred = response_content["predicted_result"]
                    meaning = response_content["meaning"]
                    conf = response_content.get("confidence", "N/A")

                    # BEAUTIFUL RESULT CARD
                    html_result = f"""
                    <h2>🩺 Prediction Result</h2>

                    <div style="
                        background-color:#111418; 
                        padding:20px; 
                        border-radius:12px; 
                        color:#e0e0e0; 
                        font-size:20px; 
                        line-height:1.8;
                    ">
                        <p><strong>Diagnosis:</strong> {response_content['predicted_result']}</p>
                        <p><strong>Meaning:</strong> {response_content['meaning']}</p>
                        <p><strong>Confidence:</strong> {response_content['confidence']}</p>
                    </div>
                    """

                    result_container.markdown(html_result, unsafe_allow_html=True)

                    



                
                else:
                    st.toast(
                        f':red[Status {predict_response.status_code}. Backend error.]',
                        icon="🔴"
                    )

            except Exception as e:
                st.toast(':red[Prediction failed. Check backend logs.]', icon="🔴")
                LOGGER.error(e)

        else:
            st.toast(':red[Please upload a valid JSON file.]', icon="❗")


if __name__ == "__main__":
    run()
