
# PDF Studio

**Your images. One PDF.**

Convert multiple JPG, JPEG and PNG images into a single PDF document.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Open_PDF_Studio-007AFF?style=for-the-badge)](https://pdf-studio-dev.streamlit.app)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image_Processing-grey)

## Interface

![PDF Studio](screenshots/homepage.png)

## Methodology

```mermaid
flowchart TD
    A[Upload Images] --> B[Validate Images]
    B --> C{Valid Image?}
    C -->|Yes| D[Convert to RGB]
    C -->|No| E[Skip Invalid Image]
    D --> F[Collect Valid Images]
    E --> F
    F --> G{Any Valid Images?}
    G -->|Yes| H[Generate PDF using BytesIO]
    G -->|No| I[Display Error]
    H --> J[Download PDF]
```

## Input

Upload multiple images.

![Image Upload and Conversion](screenshots/conversion.png)

## Output

Download a single multi-page PDF.

![Generated PDF](screenshots/output.png)

## Run Locally

```bash
git clone https://github.com/Devanshi-Thakur/image-to-pdf.git
cd image-to-pdf
pip install -r requirements.txt
streamlit run app.py
```
