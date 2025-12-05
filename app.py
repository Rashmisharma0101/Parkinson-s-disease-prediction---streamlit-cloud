
import os
import streamlit as st
st.write("Current working directory:", os.getcwd())
st.write("Files in current directory:", os.listdir())

import streamlit as st
import pickle
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PICKLE_PATH = os.path.join(BASE_DIR, "parkinson_xgb_model.pkl")

with open("parkinson_xgb_model.pkl", "rb") as f:
    model = pickle.load(f)
    
st.title("Parkinson's Disease prediction")

# user inputs
MDVP_Fo = st.number_input("MDVP:Fo(Hz)")
MDVP_Fhi = st.number_input("MDVP:Fhi(Hz)")
MDVP_Flo = st.number_input("MDVP:Flo(Hz)")
MDVP_Jitter = st.number_input("MDVP:Jitter(%)")
MDVP_Jitter_Abs = st.number_input("MDVP:Jitter(Abs)")
MDVP_RAP = st.number_input("MDVP:RAP")
MDVP_PPQ = st.number_input("MDVP:PPQ")
Jitter_DDP = st.number_input("Jitter:DDP")
MDVP_Shimmer = st.number_input("MDVP:Shimmer")
MDVP_Shimmer_dB = st.number_input("MDVP:Shimmer(dB)")
Shimmer_APQ3 = st.number_input("Shimmer:APQ3")
Shimmer_APQ5 = st.number_input("Shimmer:APQ5")
MDVP_APQ = st.number_input("MDVP:APQ")
Shimmer_DDA = st.number_input("Shimmer:DDA")
NHR = st.number_input("NHR")
HNR = st.number_input("HNR")
RPDE = st.number_input("RPDE")
DFA = st.number_input("DFA")
spread1 = st.number_input("spread1")
spread2 = st.number_input("spread2")
D2 = st.number_input("D2")
PPE = st.number_input("PPE")



if st.button("Predict"):
    features = np.array([[MDVP_Fo, MDVP_Fhi, MDVP_Flo, MDVP_Jitter,
                          MDVP_Jitter_Abs, MDVP_RAP, MDVP_PPQ, Jitter_DDP,
                          MDVP_Shimmer, MDVP_Shimmer_dB, Shimmer_APQ3, Shimmer_APQ5,
                          MDVP_APQ, Shimmer_DDA, NHR, HNR, RPDE, DFA,
                          spread1, spread2, D2, PPE]])
    prediction = model.predict(features)[0]

    if prediction == 1:
        st.error("⚠ Likely Parkinson’s Disease")
    else:
        st.success("✔ Healthy (No Parkinson’s Detected)")
    
