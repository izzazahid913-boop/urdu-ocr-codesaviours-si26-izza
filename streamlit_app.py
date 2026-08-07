import streamlit as st
from PIL import Image
import torch
from transformers import TrOCRProcessor, VisionEncoderDecoderModel

st.set_page_config(
    page_title="Urdu OCR",
    page_icon="📄"
)

st.title("Urdu OCR - Code Saviours SI-26")
st.write("Upload an Urdu image to extract text.")

@st.cache_resource
def load_model():
    processor = TrOCRProcessor.from_pretrained(
        "microsoft/trocr-base-printed",
        use_fast=False
    )

    model = VisionEncoderDecoderModel.from_pretrained(
        "microsoft/trocr-base-printed"
    )

    return processor, model


uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    if st.button("Extract Text"):

        with st.spinner("Processing image..."):

            try:
                processor, model = load_model()

                pixel_values = processor(
                    images=image,
                    return_tensors="pt"
                ).pixel_values

                generated_ids = model.generate(pixel_values)

                extracted_text = processor.batch_decode(
                    generated_ids,
                    skip_special_tokens=True
                )[0]

                st.success("OCR completed successfully!")

                st.subheader("Extracted Text")
                st.write(extracted_text)

            except Exception as e:
                st.error(f"Error: {e}")
