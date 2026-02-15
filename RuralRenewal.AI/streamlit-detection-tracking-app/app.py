# Python In-built packages
from pathlib import Path
import PIL
import os
os.environ["PAFY_BACKEND"] = "internal"

# External packages
import streamlit as st

# Local Modules
import settings
import helper

# Setting page layout
st.set_page_config(
    page_title="Waste Classification using YOLOv8",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# # Add custom styling to match your image
# st.markdown(f"""
#     <style>
#         /* Sidebar Styling */
#         .sidebar .sidebar-content {{
#             background-color: #BCA4A3; /* Lavender for sidebar */
#         }}
        
#         /* Main Content Background */
#         .stApp {{
#             background-color: #b1c986; /* Light green for main content */
#         }}
        
#         /* Text Styling */
#         h1, h2, h3, h4, h5, h6, p {{
#             color: #000000; /* Black text */
#         }}
#         label, .stTextInput, .stFileUploader {{
#             color: #000000 !important; /* Black text for inputs */
#         }}

#         /* Inputs and Buttons */
#         input, textarea {{
#             background-color: #FFFFFF; /* White input background */
#             color: #000000; /* Black input text */
#             border: 2px solid #d62482; /* Pink border */
#             border-radius: 5px;
#             padding: 10px;
#             font-size: 14px;
#         }}
#         .stButton > button {{
#             background-color: #d62482; /* Pink button */
#             color: #FFFFFF; /* White text */
#             border-radius: 5px;
#             font-size: 16px;
#             padding: 10px 20px;
#             border: none;
#         }}
#         .stButton > button:hover {{
#             background-color: #c2186e; /* Darker pink for hover */
#         }}

#         /* Drag-and-Drop Styling */
#         .stFileUploader {{
#             background-color: #d1c0d8; /* Lavender for uploader */
#             border: 1px solid #d62482; /* Pink border */
#         }}

#         /* Image Captions */
#         .stImage {{
#             text-align: center;
#         }}

#         /* Detection Results Styling */
#         .st-expander {{
#             background-color: #d1c0d8; /* Lavender for expander */
#             border: 1px solid #d62482; /* Pink border */
#             border-radius: 5px;
#             padding: 10px;
#         }}
#     </style>
# """, unsafe_allow_html=True)

# Main page heading
st.markdown("<h1>Waste Classification using YOLOv8</h1>", unsafe_allow_html=True)

# Sidebar
st.sidebar.header("ML Model Config")

# Model Options
model_type = st.sidebar.radio(
    "Select Task", ['Detection'])

confidence = float(st.sidebar.slider(
    "Select Model Confidence", 25, 100, 40)) / 100

# Selecting Detection Or Segmentation
if model_type == 'Detection':
    model_path = Path(settings.DETECTION_MODEL)
elif model_type == 'Segmentation':
    model_path = Path(settings.SEGMENTATION_MODEL)

# Load Pre-trained ML Model
try:
    model = helper.load_model(model_path)
except Exception as ex:
    st.error(f"Unable to load model. Check the specified path: {model_path}")
    st.error(ex)

st.sidebar.header("Image/Video Config")
source_radio = st.sidebar.radio(
    "Select Source", settings.SOURCES_LIST)

source_img = None
# If image is selected
if source_radio == settings.IMAGE:
    source_img = st.sidebar.file_uploader(
        "Choose an image...", type=("jpg", "jpeg", "png", 'bmp', 'webp'))

    col1, col2 = st.columns(2)

    with col1:
        try:
            if source_img is None:
                default_image_path = str(settings.DEFAULT_IMAGE)
                default_image = PIL.Image.open(default_image_path)
                st.image(default_image_path, caption="Default Image",
                         use_column_width=True)
            else:
                uploaded_image = PIL.Image.open(source_img)
                st.image(source_img, caption="Uploaded Image",
                         use_column_width=True)
        except Exception as ex:
            st.error("Error occurred while opening the image.")
            st.error(ex)

    with col2:
        if source_img is None:
            default_detected_image_path = str(settings.DEFAULT_DETECT_IMAGE)
            default_detected_image = PIL.Image.open(
                default_detected_image_path)
            st.image(default_detected_image_path, caption='Detected Image',
                     use_column_width=True)
        else:
            if st.sidebar.button('Detect Objects'):
                res = model.predict(uploaded_image,
                                    conf=confidence
                                    )
                boxes = res[0].boxes
                res_plotted = res[0].plot()[:, :, ::-1]
                st.image(res_plotted, caption='Detected Image',
                         use_column_width=True)
                try:
                    with st.expander("Detection Results"):
                        for box in boxes:
                            st.write(box.data)
                except Exception as ex:
                    st.write("No image is uploaded yet!")

elif source_radio == settings.WEBCAM:
    helper.play_webcam(confidence, model)

else:
    st.error("Please select a valid source type!")
