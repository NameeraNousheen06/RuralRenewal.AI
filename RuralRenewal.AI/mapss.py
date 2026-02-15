import streamlit as st
import openai
import math
import base64
import pandas as pd
import requests
from PIL import Image
from pathlib import Path
import streamlit as st
import openai
import os
import math
import base64
# Set up the page
st.set_page_config(page_title="RuralRenewal.AI", page_icon="🌱", layout="wide")
# Load OpenAI API key securely
openai.api_key = os.getenv("OPENAI_API_KEY")  # Store API Key in environment variables securely

# def add_bg_from_local(image_path):
#     """Add a background image from a local file."""
#     with open(image_path, "rb") as f:
#         image_data = f.read()
#     encoded_image = base64.b64encode(image_data).decode('utf-8')  # Correct way to encode image data to base64
#     st.markdown(
#         f"""
#         <style>
#         .stApp {{
#             background-image: url("data:image/jpg;base64,{encoded_image}");
#             background-size: cover;
#         }}
#         </style>
#         """,
#         unsafe_allow_html=True
#     )

def calculate_facilities(total_area):
    """Calculate number of buildings & facilities based on total land area."""
    total_area_sqft = total_area * 10.764  # Convert sq meters to sq feet
    num_houses = total_area_sqft // 5000  # Each house = 5000 sq feet
    return {
        "houses": int(num_houses),
        "schools": math.ceil(num_houses / 60),
        "hospitals": math.ceil(num_houses / 40),
        "clinics": math.ceil(num_houses / 15),
        "police_stations": math.ceil(num_houses / 35),
        "retail_stores": math.ceil(num_houses / 10),
    }


# Page Title
st.markdown("<h1 style='text-align: center; color: green;'>RuralRenewal.AI</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: gray;'>Empowering Rural Development with AI-Driven Tools</h4>", unsafe_allow_html=True)

# Tabs: Combine all tabs from the three codes
tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8, tab9, tab10, tab11 = st.tabs([
    "AI Rural Development Planner",
    "Facility Ratio Calculator",
    "Green Material Checker",
    "Waste-to-Building Materials",
    "Green Infrastructure Advisor",
    "Green Building Rating",
    "Energy Consumption Optimization",
    "Green Certifications",
    "YOLOv8 Waste Detection",
    "Image-Based Detection",
    "Webcam Detection"
])

# Tab 1: AI Rural Development Planner
with tab1:
    st.header("🏡 AI Rural Development Planner")
    
    def calculate_facilities(total_area):
        total_area_sqft = total_area * 10.764
        num_houses = total_area_sqft // 5000
        return {
            "houses": int(num_houses),
            "schools": math.ceil(num_houses / 60),
            "hospitals": math.ceil(num_houses / 40),
            "clinics": math.ceil(num_houses / 15),
            "police_stations": math.ceil(num_houses / 35),
            "retail_stores": math.ceil(num_houses / 10),
        }
    
    total_area = st.number_input("Enter Total Land Area (sq meters):", min_value=500, step=100)
    generate = st.button("Generate Development Plan")
    if generate:
        facilities = calculate_facilities(total_area)
        st.subheader("📊 Infrastructure Plan")
        st.write(f"Houses: {facilities['houses']}")
        st.write(f"Schools: {facilities['schools']}")
        st.write(f"Hospitals: {facilities['hospitals']}")
        st.write(f"Clinics: {facilities['clinics']}")

# Tab 2: Facility Ratio Calculator
with tab2:
    st.header("📊 Facility Ratio Calculator")
    
    def count_facilities_osm(lat, lon, radius=100000):
        # OSM API integration placeholder
        return {"schools": 5, "hospitals": 2}  # Mock data
    
    def calculate_ratios(population, counts):
        return {key: count / population if population > 0 else 0 for key, count in counts.items()}
    
    population = st.number_input("Population:", min_value=1)
    latitude = st.number_input("Latitude:")
    longitude = st.number_input("Longitude:")
    if st.button("Calculate Facility Ratios"):
        counts = count_facilities_osm(latitude, longitude)
        ratios = calculate_ratios(population, counts)
        for key, value in ratios.items():
            st.write(f"{key.title()}: {value:.5f}")

# Tab 3: Green Material Checker
with tab3:
    st.header("🌿 Green Material Checker")
    materials_input = st.text_area("Enter materials (comma-separated):")
    if st.button("Analyze Materials"):
        materials = [mat.strip() for mat in materials_input.split(",")]
        st.write("Analyzed Materials:")
        for mat in materials:
            st.write(f"{mat}: Analysis Pending (Placeholder)")

# Tab 4: Waste-to-Building Materials
with tab4:
    st.header("♻️ Waste-to-Building Materials")
    waste_input = st.text_area("Enter waste materials:")
    if st.button("Generate Building Material Insights"):
        st.write(f"Insights for {waste_input}: Placeholder")

# Tab 5: Green Infrastructure Advisor
with tab5:
    st.header("🏗️ Green Infrastructure Advisor")
    waste = st.text_area("Describe available waste:")
    project_type = st.selectbox("Select project type:", ["Eco-park", "Green Roof", "Bio-wall"])
    if st.button("Generate Project Plan"):
        st.write(f"Plan for {project_type} using {waste}: Placeholder")

# Tab 6: Green Building Rating
with tab6:
    st.header("🏡 Green Building Rating")
    questions = [
        "Does the building use renewable energy sources like solar panels?",
        "Are rainwater harvesting systems implemented?",
        "Does the building have a green roof or community garden?",
    ]
    score = 0
    for idx, question in enumerate(questions):
        response = st.radio(f"Q{idx+1}: {question}", ["Yes", "Partially", "No"])
        score += {"Yes": 2, "Partially": 1, "No": 0}[response]
    if st.button("Generate Rating"):
        st.write(f"Green Building Score: {score}/6")

# Tab 7: Energy Consumption Optimization
with tab7:
    st.header("⚡ Energy Consumption Optimization")
    area = st.number_input("Building area (sq. meters):", min_value=10, step=1)
    floors = st.number_input("Number of floors:", min_value=1, step=1)
    green_roof = st.selectbox("Green Roof Type:", ["None", "Partial", "Full"])
    bio_wall = st.selectbox("Bio-wall Usage:", ["None", "Indoor", "Outdoor"])
    if st.button("Calculate Energy Consumption"):
        energy = area * floors * 100
        st.write(f"Energy Consumption: {energy} kWh (Placeholder)")

# Tab 8: Green Certifications
with tab8:
    st.header("✅ Green Certifications")
    project_name = st.text_input("Project Name:")
    eco_features = st.text_area("Describe eco-friendly features:")
    if st.button("Get Certification Recommendations"):
        st.write(f"Certifications for {project_name}: Placeholder")

# Tab 9: YOLOv8 Waste Detection
with tab9:
    st.header("🗑️ Waste Classification using YOLOv8")
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
        st.write("Detection results: Placeholder")

# Tab 10: Image-Based Detection
with tab10:
    st.header("📊 Estimated Infrastructure Breakdown")
    if "config" in st.session_state:
            config = st.session_state["config"]
            facility_data = calculate_facilities(config["total_area"])
            st.write(f"🏡 *Houses*: {facility_data['houses']}")
            st.write(f"🏫 *Schools*: {facility_data['schools']}")
            st.write(f"🏥 *Hospitals*: {facility_data['hospitals']}")
            st.write(f"🩺 *Clinics*: {facility_data['clinics']}")
            st.write(f"🚔 *Police Stations*: {facility_data['police_stations']}")
            st.write(f"🏢 *Retail Stores*: {facility_data['retail_stores']}")
    else:
            st.warning("Please configure the plan in 'Configure Plan' tab first.")

# Tab 11: Webcam Detection
with tab11:
    st.header("🎥 Webcam Detection")
    st.write("Webcam detection placeholder functionality.")
