import streamlit as st
from PIL import Image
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
        "microsoft/trocr-base-printed"
    )
    model = VisionEncoderDecoderModel.from_pretrained(
        "microsoft/trocr-base-printed"
    )
    return processor, model

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption="Uploaded Image", use_container_width=True)

    if st.button("Extract Text"):
        with st.spinner("Processing..."):
            processor, model = load_model()

            pixel_values = processor(
                images=image,
                return_tensors="pt"
            ).pixel_values

            generated_ids = model.generate(pixel_values)

            text = processor.batch_decode(
                generated_ids,
                skip_special_tokens=True
            )[0]

            st.success("OCR completed!")
            st.subheader("Extracted Text")
            st.write(text)
