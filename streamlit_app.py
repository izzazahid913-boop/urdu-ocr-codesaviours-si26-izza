import streamlit as st
import torch
from transformers import TrOCRProcessor, VisionEncoderDecoderModel
from PIL import Image

st.set_page_config(page_title="Urdu OCR", page_icon="📄")

st.title("Urdu OCR - Code Saviours SI-26")
st.write("Upload an Urdu text image and extract the text.")

@st.cache_resource
def load_model():
    model_path = "SI26-urdu-ocr-model"   # model folder
    processor = TrOCRProcessor.from_pretrained(model_path)
    model = VisionEncoderDecoderModel.from_pretrained(model_path)
    model.eval()
    return processor, model

processor, model = load_model()

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Extract Text"):
        pixel_values = processor(image, return_tensors="pt").pixel_values

        with torch.no_grad():
            generated_ids = model.generate(pixel_values)

        text = processor.batch_decode(
            generated_ids,
            skip_special_tokens=True
        )[0]

        st.success("Extracted Text")
        st.write(text)
