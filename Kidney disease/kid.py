import streamlit as st 
import pandas as pd
import numpy as np 
import pickle as pk 

st.set_page_config(page_title="Kidney Disease Prediction", layout="centered")

model=pk.load(open('model.pkl','rb')) 
scaler=pk.load(open('scaler.pkl','rb')) 

st.header('KIDNEY DISEASE Prediction App') 

st.markdown("Enter patient clinical details below:")


age = st.number_input("Age", min_value=1, max_value=100)
bp = st.number_input("Blood Pressure", min_value=50, max_value=200)
sg = st.selectbox("Specific Gravity", [1.005, 1.010, 1.015, 1.020, 1.025])
al = st.slider("Albumin", 0, 5)
su = st.slider("Sugar", 0, 5)
bgr = st.number_input("Blood Glucose Random")
bu = st.number_input("Blood Urea")
sc = st.number_input("Serum Creatinine")
sod = st.number_input("Sodium")
pot = st.number_input("Potassium")
hemo = st.number_input("Hemoglobin")
pcv = st.number_input("Packed Cell Volume")
wc = st.number_input("White Blood Cell Count")
rc = st.number_input("Red Blood Cell Count")

rbc = st.selectbox("Red Blood Cells", ["normal", "abnormal"])
pc = st.selectbox("Pus Cell", ["normal", "abnormal"])
pcc = st.selectbox("Pus Cell Clumps", ["present", "notpresent"])
ba = st.selectbox("Bacteria", ["present", "notpresent"])
htn = st.selectbox("Hypertension", ["yes", "no"])
dm = st.selectbox("Diabetes Mellitus", ["yes", "no"])
cad = st.selectbox("Coronary Artery Disease", ["yes", "no"])
appet = st.selectbox("Appetite", ["good", "poor"])
pe = st.selectbox("Pedal Edema", ["yes", "no"])
ane = st.selectbox("Anemia", ["yes", "no"])

binary_map = {
    "normal": 1, "abnormal": 0,
    "present": 1, "notpresent": 0,
    "yes": 1, "no": 0,
    "good": 1, "poor": 0
}

rbc = binary_map[rbc]
pc = binary_map[pc]
pcc = binary_map[pcc]
ba = binary_map[ba]
htn = binary_map[htn]
dm = binary_map[dm]
cad = binary_map[cad]
appet = binary_map[appet]
pe = binary_map[pe]
ane = binary_map[ane]

if st.button(" Predict"):
    input_data = np.array([[age, bp, sg, al, su, rbc, pc, pcc, ba,
                             bgr, bu, sc, sod, pot, hemo, pcv, wc, rc,
                             htn, dm, cad, appet, pe, ane]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error(" Kidney Disease Detected")
    else:
        st.success(" No Kidney Disease Detected")


