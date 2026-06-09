import streamlit as st
import easyocr
from PIL import Image
import numpy as np

st.set_page_config(page_title="稳定OCR工具", page_icon="📷")
st.title("📷 稳定上线 OCR 图片文字识别（EasyOCR）")

st.write("上传图片，识别中英文文字")

# 初始化 OCR 模型
@st.cache_resource
def get_reader():
    return easyocr.Reader(['ch_sim','en'])

reader = get_reader()

uploaded_file = st.file_uploader("上传图片", type=["png","jpg","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="上传的图片", use_column_width=True)
    img = np.array(image)

    st.write("识别中... ⏳")
    result = reader.readtext(img)
    text_output = "\n".join([line[1] for line in result])
    if not text_output.strip():
        st.warning("未识别到文字，请尝试清晰图片。")
    else:
        st.success("识别完成 ✅")
        st.text_area("识别结果", text_output, height=300)
