import streamlit as st
import easyocr
from PIL import Image
import numpy as np

st.title("📷 OCR图片文字识别（EasyOCR版）")

reader = easyocr.Reader(['ch_sim','en'])

uploaded_file = st.file_uploader("上传图片", type=["png","jpg","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="原图", use_column_width=True)
    img = np.array(image)

    st.write("识别中... ⏳")
    result = reader.readtext(img)
    text_output = "\n".join([line[1] for line in result])
    st.text_area("识别结果", text_output, height=300)
