import streamlit as st
import numpy as np
import joblib

# Modeli Yükle
model = joblib.load("breast_cancer_brca.pkl")

st.title("🩺 BRCA - Meme Kanseri Hayatta Kalma Tahmini")
st.write("Hastanın klinik verilerine göre hayatta kalma durumunu tahmin edin.")

# Kullanıcı Giriş Alanları
age = st.number_input("Yaş", min_value=1, max_value=120, value=50)
gender = st.selectbox("Cinsiyet", options=["Kadın", "Erkek"])
gender_val = 1 if gender == "Kadın" else 0

st.subheader("Protein Ekspresyon Seviyeleri")
p1 = st.slider("Protein 1", -2.0, 2.0, 0.0)
p2 = st.slider("Protein 2", -2.0, 2.0, 0.0)
p3 = st.slider("Protein 3", -2.0, 2.0, 0.0)
p4 = st.slider("Protein 4", -2.0, 2.0, 0.0)

stage = st.selectbox("Tümör Evresi (Tumor Stage)", options=["Evre I", "Evre II", "Evre III"])
stage_val = {"Evre I": 1, "Evre II": 2, "Evre III": 3}[stage]

# Tahmin Butonu
if st.button("Durumu Tahmin Et"):
    input_data = np.array([[age, gender_val, p1, p2, p3, p4, stage_val]])
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.success("🎯 Tahmin: Hasta **Hayatta (Alive)**")
    else:
        st.error("⚠️ Tahmin: Hasta **Vefat Etmiş (Dead)**")