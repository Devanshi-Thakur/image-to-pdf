import streamlit as st
from PIL import Image , UnidentifiedImageError 
from converter import generate_pdf

st.set_page_config(
    page_title="PDF Studio",
    page_icon="📄",
    layout="centered"
)

st.markdown("""
<style>
    .block-container {
        max-width: 850px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    h1 {
        font-weight: 700;
        letter-spacing: -1.8px;
    }

    [data-testid="stFileUploaderDropzone"] {
        background-color: white;
        border: 2px dashed #C7C7CC;
        border-radius: 18px;
        padding: 30px;
    }

    .stButton button,
    .stDownloadButton button {
        border-radius: 12px;
        min-height: 48px;
        font-weight: 600;
    }

[data-testid="stFileUploaderDropzone"] {
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
}


.stDownloadButton button {
    background-color: #0071E3;
    color: white;
    border: none;
    width: 100%;
}

.stDownloadButton button:hover {
    background-color: #005BB5;
    color: white;
}

.success-box {
    background-color: #14532D;
    color: white;
    padding: 16px;
    border-radius: 12px;
    text-align: center;
    font-weight: 500;
    margin: 12px 0;
}

.count-box {
    border: 2px dotted #86868B;
    border-radius: 12px;
    padding: 14px;
    text-align: center;
    margin: 12px 0;
}

[data-testid="stAlertContentSuccess"] {
    width: 100%;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.caption("PDF STUDIO  |  IMAGE CONVERTER")
st.title("Your images. One PDF.")
st.write(
    "Transform your JPG, JPEG and PNG images "
    "into a single PDF document."
)
st.divider()
uploaded_files = st.file_uploader(label = "Upload your images",type = ["JPG","JPEG","PNG"],accept_multiple_files = True)

if len(uploaded_files)> 0:
    listofimg = []
    for uploads in uploaded_files:
        try:
            img = Image.open(uploads)
            rgb_img = img.convert("RGB")
            listofimg.append(rgb_img)
        except (UnidentifiedImageError, OSError):
            st.error(f"Unable to process {uploads.name}")
    count = len(listofimg)
    st.write(f"Images successfully processed: {count}")
    if len(listofimg) > 0 :
        pdf_buffer = generate_pdf(listofimg)
        # st.write(len(pdf_buffer.getvalue())) - PDF byte count
        st.download_button(label = "Download PDF",data = pdf_buffer, file_name = "downloadfile.pdf", mime = "application/pdf")
        st.success("Your PDF is ready for download")
    else:
        st.write("No valid images found")
else:
    st.write("Upload images as JPG or JPEG or PNG")

