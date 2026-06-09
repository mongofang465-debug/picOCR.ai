import streamlit as st
from PIL import Image
import pytesseract

# Windows 系统需要指定 tesseract 路径（非必须）
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.set_page_config(page_title="稳定OCR工具", page_icon="📷")
st.title("📷 稳定上线 OCR 图片文字识别")

st.write("上传图片，识别中英文文字，直接显示结果。")

uploaded_file = st.file_uploader("选择图片文件", type=["png","jpg","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="上传的图片", use_column_width=True)

    st.write("正在识别文字... ⏳")
    try:
        text = pytesseract.image_to_string(image, lang='eng+chi_sim')  # 支持中英文
        if text.strip() == "":
            st.warning("未识别到文字，请尝试清晰图片或更换图片。")
        else:
            st.success("识别完成 ✅")
            st.text_area("识别结果", text, height=300)
    except Exception as e:
        st.error(f"OCR识别失败：{e}")
