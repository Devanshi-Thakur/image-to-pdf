from io import BytesIO
def generate_pdf(listofimg):
    pdf_buffer = BytesIO()
    listofimg[0].save(pdf_buffer,format = "PDF",save_all = True, append_images = listofimg[1:])
    pdf_buffer.seek(0)
    return pdf_buffer