import streamlit as st
from PIL import Image

st.set_page_config(
    page_title="Urdu OCR",
    page_icon="📄"
)

st.title("Urdu OCR - Code Saviours SI-26")

st.write("Upload an Urdu image to test the interface.")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    if st.button("Extract Text"):
        st.success("Application is working successfully.")
        st.info("OCR model deployment is under configuration.")
