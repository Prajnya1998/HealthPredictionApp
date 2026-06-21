import streamlit as st
import pandas as pd
from datetime import date

from database import (
    insert_patient,
    view_patients,
    update_patient,
    delete_patient
)

from ai_service import get_health_remark

st.set_page_config(page_title="Health Prediction App")

st.title("🏥 Health Prediction Application")

menu = [
    "Create Patient",
    "View Patients",
    "Update Patient",
    "Delete Patient"
]

choice = st.sidebar.selectbox("Menu", menu)

# =========================
# CREATE PATIENT
# =========================

if choice == "Create Patient":

    fullname = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        value=date(1998, 1, 1),
        min_value=date(1950, 1, 1),
        max_value=date.today()
    )

    username = st.text_input("Email Username")

    domain = st.selectbox(
        "Email Domain",
        [
            "@gmail.com",
            "@yahoo.com",
            "@outlook.com",
            "@icloud.com",
            "@apple.com"
        ]
    )

    email = username + domain

    glucose = st.number_input("Glucose", min_value=0.0)

    haemoglobin = st.number_input("Haemoglobin", min_value=0.0)

    cholesterol = st.number_input("Cholesterol", min_value=0.0)

    if st.button("Predict & Save"):

        remarks = get_health_remark(
            glucose,
            haemoglobin,
            cholesterol
        )

        insert_patient(
            fullname,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Patient Saved Successfully")
        st.info(remarks)

# =========================
# VIEW PATIENTS
# =========================

elif choice == "View Patients":

    data = view_patients()

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "Remarks"
        ]
    )

    st.dataframe(df)

# =========================
# UPDATE PATIENT
# =========================

elif choice == "Update Patient":

    st.subheader("Update Patient")

    patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        step=1
    )

    fullname = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        value=date(1998, 1, 1),
        min_value=date(1950, 1, 1),
        max_value=date.today()
    )

    username = st.text_input("Email Username")

    domain = st.selectbox(
        "Email Domain",
        [
            "@gmail.com",
            "@yahoo.com",
            "@outlook.com",
            "@icloud.com",
            "@apple.com"
        ],
        key="update_domain"
    )

    email = username + domain

    glucose = st.number_input(
        "Glucose",
        min_value=0.0,
        key="update_glucose"
    )

    haemoglobin = st.number_input(
        "Haemoglobin",
        min_value=0.0,
        key="update_haemoglobin"
    )

    cholesterol = st.number_input(
        "Cholesterol",
        min_value=0.0,
        key="update_cholesterol"
    )

    if st.button("Update Patient"):

        remarks = get_health_remark(
            glucose,
            haemoglobin,
            cholesterol
        )

        update_patient(
            patient_id,
            fullname,
            str(dob),
            email,
            glucose,
            haemoglobin,
            cholesterol,
            remarks
        )

        st.success("Patient Updated Successfully")
        st.info(remarks)

# =========================
# DELETE PATIENT
# =========================

elif choice == "Delete Patient":

    st.subheader("Delete Patient")

    patient_id = st.number_input(
        "Enter Patient ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        delete_patient(patient_id)

        st.success(
            f"Patient {patient_id} Deleted Successfully"
        )