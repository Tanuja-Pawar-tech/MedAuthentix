from datetime import date

import streamlit as st
from PIL import Image

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="MedAuthentix",
    page_icon="🩺",
    layout="wide"
)

# ---------------- BLUE & WHITE THEME ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(180deg, #F2F8FE 0%, #FFFFFF 44%);
    color: #334E68;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #E8F3FC;
    border-right: 1px solid #D5E7F5;
}

[data-testid="stSidebar"] * {
    color: #123B63;
}

h1, h2, h3 {
    color: #123B63 !important;
    font-weight: 700;
    letter-spacing: -0.02em;
}

p, label {
    color: #334E68;
}

.stButton > button {
    background-color: #1677C8;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 0.65rem 1.2rem;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #0D5595;
    color: white;
    border: none;
}

[data-testid="stTextInput"] input,
[data-testid="stDateInput"] input {
    border: 1px solid #B5D2EB;
    border-radius: 9px;
    background-color: white;
}

[data-testid="stFileUploader"] {
    background-color: white;
    border: 1px dashed #1677C8;
    border-radius: 10px;
    padding: 12px;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 16px;
    border-radius: 14px;
    border: 1px solid #D5E7F5;
    box-shadow: 0 4px 16px rgba(27, 74, 112, 0.04);
}

hr {
    border-color: #C8DDED;
}

.hero {
    background: linear-gradient(120deg, #E7F3FF, #FFFFFF);
    border: 1px solid #D5E7F5;
    border-radius: 18px;
    padding: 2rem 2.2rem;
    margin: 0.5rem 0 1.4rem;
}

.eyebrow {
    color: #1677C8;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    font-size: 0.76rem;
    font-weight: 700;
}

.hero h1 {
    margin: 0.35rem 0 0.6rem;
    color: #123B63;
    font-size: clamp(2rem, 4vw, 3rem);
}

.hero p {
    color: #45627C;
    font-size: 1.05rem;
    max-width: 720px;
    margin-bottom: 0;
}

.info-card {
    background: white;
    border: 1px solid #D5E7F5;
    border-radius: 14px;
    padding: 1.1rem 1.2rem;
    min-height: 135px;
    box-shadow: 0 4px 16px rgba(27, 74, 112, 0.04);
}

.status-pill {
    display: inline-block;
    color: #805500;
    background: #FFF4D6;
    border: 1px solid #F3D889;
    padding: 0.35rem 0.7rem;
    border-radius: 999px;
    font-size: 0.83rem;
    font-weight: 700;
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

    st.markdown(
        """
        <section class="hero">
            <div class="eyebrow">Medicine packaging screening</div>
            <h1>Confidence starts with a closer look.</h1>
            <p>MedAuthentix is a clear, approachable interface for reviewing medicine
            package details. Capture or upload a package and explore a sample screening
            experience.</p>
        </section>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            '<div class="info-card"><h3>📷 Capture or upload</h3>'
            '<p>Use your camera or choose a package photo from your device.</p></div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            '<div class="info-card"><h3>🧾 Add package details</h3>'
            '<p>Enter the medicine name, batch number and expiry date.</p></div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            '<div class="info-card"><h3>🔎 View a sample result</h3>'
            '<p>See how screening information could appear in a future version.</p></div>',
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.subheader("Designed for a simple screening workflow")
    st.write(
        "The current prototype focuses on an easy-to-follow experience. "
        "It does not verify medicine authenticity or analyze package images."
    )
    st.caption("Frontend demonstration only · No backend, OCR, machine learning or database is connected.")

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

    st.markdown(
        """
        <div class="eyebrow">Screening workspace</div>
        <h1>Medicine package scanner</h1>
        <p>Capture the package or upload an image, then enter the details shown on it.</p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    image_col, details_col = st.columns([1.05, 0.95], gap="large")

    with image_col:
        st.subheader("1. Add a package image")
        camera_photo = st.camera_input("Take a photo")
        uploaded_file = st.file_uploader(
            "Or upload an image",
            type=["jpg", "jpeg", "png"],
            help="Supported formats: JPG and PNG."
        )

        image_file = camera_photo if camera_photo is not None else uploaded_file
        if image_file is not None:
            image = Image.open(image_file)
            st.image(image, caption="Package image preview", use_container_width=True)

    with details_col:
        st.subheader("2. Enter package details")
        medicine_name = st.text_input(
            "Medicine name",
            placeholder="e.g., Paracetamol 500 mg"
        )
        batch_number = st.text_input(
            "Batch number",
            placeholder="Enter the batch number"
        )
        expiry_date = st.date_input(
            "Expiry date",
            value=date.today(),
            format="DD/MM/YYYY",
            help="Choose the expiry date printed on the package."
        )
        st.caption("Details are held only in this demo session.")

    st.markdown("---")

    if st.button("Continue to sample result", use_container_width=True):

        if image_file is None:
            st.warning("Please capture or upload a medicine image.")

        elif not medicine_name.strip() or not batch_number.strip():
            st.warning("Please fill in all medicine information.")

        else:
            st.session_state.medicine_checked = True
            st.session_state.medicine_name = medicine_name.strip()
            st.session_state.batch_number = batch_number.strip()
            st.session_state.expiry_date = expiry_date.strftime("%d/%m/%Y")
            st.success("Details added. Open Screening Result to view the sample.")

# ---------------- SCREENING RESULT PAGE ----------------

elif page == "Screening Result":

    st.markdown(
        """
        <div class="eyebrow">Screening summary</div>
        <h1>Medicine screening result</h1>
        <p>A sample of how package details and screening status may appear.</p>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.medicine_checked:
        medicine_name = st.session_state.medicine_name
        batch_number = st.session_state.batch_number
        expiry_date = st.session_state.expiry_date
    else:
        medicine_name = "Sample medicine"
        batch_number = "DEMO-BATCH-001"
        expiry_date = "31/12/2027"
        st.info("Showing illustrative sample details. Add your own on the Medicine Scanner page.")

    status_col, note_col = st.columns([0.75, 2.25], gap="large")
    with status_col:
        st.markdown('<span class="status-pill">Demo · Not verified</span>', unsafe_allow_html=True)
    with note_col:
        st.warning(
            "No authenticity check was performed. This result is illustrative only "
            "and must not be used to decide whether a medicine is genuine or safe."
        )

    st.subheader("Package details")
    detail_col1, detail_col2, detail_col3 = st.columns(3)
    detail_col1.metric("Medicine name", medicine_name)
    detail_col2.metric("Batch number", batch_number)
    detail_col3.metric("Expiry date", expiry_date)

    st.markdown("---")
    st.subheader("Screening checks")
    check_col1, check_col2, check_col3 = st.columns(3)
    check_col1.metric("Package image", "Provided" if st.session_state.medicine_checked else "Sample")
    check_col2.metric("Batch validation", "Not performed")
    check_col3.metric("Authenticity", "Not determined")
    st.caption("Frontend prototype only. OCR, reference data and medicine verification are not connected.")

# ---------------- ABOUT PROJECT PAGE ----------------

elif page == "About Project":

    st.markdown(
        """
        <div class="eyebrow">About the project</div>
        <h1>MedAuthentix</h1>
        <p>A medicine packaging screening application prototype.</p>
        """,
        unsafe_allow_html=True
    )

    st.write(
        "MedAuthentix explores a user-friendly way to capture or upload a medicine "
        "package and review key printed details. This first release is intentionally "
        "frontend-only and demonstrates the intended user journey."
    )

    st.subheader("What this prototype includes")
    st.write("• Home page and project introduction")
    st.write("• Camera capture and image upload interface")
    st.write("• Medicine name, batch number and expiry date fields")
    st.write("• Illustrative screening result")

    st.markdown("---")

    st.subheader("Prototype boundaries")
    st.write(
        "There is no backend, OCR, machine-learning model, dataset or database in this "
        "version. The sample result is not a real medicine assessment."
    )

    st.info(
        "Built with Python and Streamlit. The interface is a starting point for future "
        "development, not a medical or product-authenticity service."
    )

# ---------------- FOOTER ----------------

st.sidebar.markdown("---")
st.sidebar.caption("MedAuthentix | Project Prototype")