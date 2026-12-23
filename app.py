import streamlit as st
from PIL import Image

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="MedAuthentix",
    page_icon="💊",
    layout="wide"
)

# ---------------- BLUE & WHITE THEME ----------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #F4F8FC;
}

/* Main Content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #E8F3FC;
}

/* Sidebar Text */
[data-testid="stSidebar"] * {
    color: #123B63;
}

/* Main Headings */
h1, h2, h3 {
    color: #123B63 !important;
    font-weight: 700;
}

/* Normal Text */
p, label {
    color: #334E68;
}

/* Buttons */
.stButton > button {
    background-color: #1677C8;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.6rem 1.2rem;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #0D5595;
    color: white;
    border: none;
}

/* Input Fields */
.stTextInput input {
    border: 1px solid #B5D2EB;
    border-radius: 8px;
    background-color: white;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    background-color: white;
    border: 1px dashed #1677C8;
    border-radius: 10px;
    padding: 12px;
}

/* Metric Cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #D5E7F5;
}

/* Horizontal Lines */
hr {
    border-color: #C8DDED;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "medicine_checked" not in st.session_state:
    st.session_state.medicine_checked = False

if "medicine_name" not in st.session_state:
    st.session_state.medicine_name = ""

# ---------------- SIDEBAR ----------------

st.sidebar.title("💊 MedAuthentix")
st.sidebar.caption("Medicine Package Screening System")

page = st.sidebar.selectbox(
    "Navigate Pages",
    [
        "Home",
        "Dashboard",
        "Medicine Scanner",
        "Screening Result",
        "About Project"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("Frontend Demonstration Version")

# ---------------- HOME PAGE ----------------

if page == "Home":

    st.title("💊 Welcome to MedAuthentix")

    st.subheader(
        "Smart Medicine Package Screening Application"
    )

    st.write(
        "MedAuthentix is a proposed application "
        "designed to help users screen medicine packaging "
        "for possible inconsistencies."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📷 Scan Medicine")
        st.write(
            "Capture a medicine package image "
            "or upload an existing image."
        )

    with col2:
        st.subheader("🔍 Screening Interface")
        st.write(
            "Enter medicine details and view "
            "the demonstration screening result."
        )

    st.markdown("---")

    st.info(
        "This is a frontend prototype. "
        "Actual medicine verification is not connected yet."
    )

# ---------------- DASHBOARD PAGE ----------------

elif page == "Dashboard":

    st.title("📊 Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Scans", "0")
    col2.metric("Images Uploaded", "0")
    col3.metric("Verification Status", "Demo")

    st.markdown("---")

    st.subheader("Application Overview")

    st.write("• Medicine image upload interface")
    st.write("• Camera capture interface")
    st.write("• Medicine information form")
    st.write("• Screening result display")

    st.info("Dashboard statistics are sample placeholders.")

# ---------------- MEDICINE SCANNER PAGE ----------------

elif page == "Medicine Scanner":

    st.title("📷 Medicine Package Scanner")

    st.write(
        "Capture a medicine package image "
        "or upload an image from your device."
    )

    st.markdown("---")

    camera_photo = st.camera_input(
        "Capture Medicine Package Using Camera"
    )

    uploaded_file = st.file_uploader(
        "Or Upload Medicine Image",
        type=["jpg", "jpeg", "png"]
    )

    image_file = camera_photo if camera_photo else uploaded_file

    if image_file is not None:

        image = Image.open(image_file)

        st.image(
            image,
            caption="Medicine Package Image",
            width=350
        )

    st.markdown("---")

    st.subheader("💊 Medicine Information")

    medicine_name = st.text_input(
        "Medicine Name",
        placeholder="Enter medicine name"
    )

    batch_number = st.text_input(
        "Batch Number",
        placeholder="Enter batch number"
    )

    expiry_date = st.text_input(
        "Expiry Date",
        placeholder="DD/MM/YYYY"
    )

    st.markdown("---")

    if st.button("Check Medicine", use_container_width=True):

        if image_file is None:
            st.warning("Please capture or upload a medicine image.")

        elif not medicine_name or not batch_number or not expiry_date:
            st.warning("Please fill in all medicine information.")

        else:
            st.session_state.medicine_checked = True
            st.session_state.medicine_name = medicine_name
            st.session_state.batch_number = batch_number
            st.session_state.expiry_date = expiry_date

            st.success("Image and medicine information received!")

            st.info(
                "Frontend demonstration only. "
                "OCR and database verification are not connected."
            )

            st.write(
                "Go to the Screening Result page "
                "to view the demonstration result."
            )

# ---------------- SCREENING RESULT PAGE ----------------

elif page == "Screening Result":

    st.title("🔍 Medicine Screening Result")

    if st.session_state.medicine_checked:

        st.subheader("Entered Medicine Details")

        st.write(
            "**Medicine Name:**",
            st.session_state.medicine_name
        )

        st.write(
            "**Batch Number:**",
            st.session_state.batch_number
        )

        st.write(
            "**Expiry Date:**",
            st.session_state.expiry_date
        )

        st.markdown("---")

        st.warning(
            "Screening is pending. Actual verification "
            "requires backend OCR and reference database integration."
        )

        st.caption(
            "This prototype cannot determine whether a medicine "
            "is genuine or counterfeit."
        )

    else:

        st.info(
            "No medicine information submitted yet. "
            "Please visit the Medicine Scanner page first."
        )

# ---------------- ABOUT PROJECT PAGE ----------------

elif page == "About Project":

    st.title("ℹ️ About MedAuthentix")

    st.subheader("Project Overview")

    st.write(
        "MedAuthentix is an OCR and image-analysis-based "
        "medicine package screening project."
    )

    st.subheader("Main Project Modules")

    st.write("1. Image Acquisition")
    st.write("2. Image Pre-processing")
    st.write("3. OCR Text Extraction")
    st.write("4. Batch Pattern Validation")
    st.write("5. Print Region Analysis")
    st.write("6. Offline Reference Database")
    st.write("7. Multilingual Voice Feedback")

    st.markdown("---")

    st.subheader("Technology Used")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• OpenCV")
    st.write("• EasyOCR")
    st.write("• SQLite")
    st.write("• Pillow")

    st.info(
        "This version contains only the frontend interface. "
        "The backend modules will be integrated separately."
    )

# ---------------- FOOTER ----------------

st.sidebar.markdown("---")
st.sidebar.caption("MedAuthentix | Project Prototype")