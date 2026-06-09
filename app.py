import streamlit as st
from PIL import Image
import pytesseract
import cv2
import numpy as np

st.set_page_config(page_title="图片文字识别OCR工具", page_icon="📷")
st.title("📷 图片文字识别（OCR）工具 MVP")

st.write("上传图片，自动识别文字并输出文本内容。")

# 上传图片
uploaded_file = st.file_uploader("选择一张图片", type=["png", "jpg", "jpeg"])

if uploaded_file:
    # 打开图片
    image = Image.open(uploaded_file)
    st.image(image, caption="上传的图片", use_column_width=True)

    # 转为灰度图像
    img_cv = np.array(image)
    if len(img_cv.shape) == 3:
        img_gray = cv2.cvtColor(img_cv, cv2.COLOR_RGB2GRAY)
    else:
        img_gray = img_cv

    st.write("正在识别文字... ⏳")

    # OCR识别
    try:
        text = pytesseract.image_to_string(img_gray, lang='chi_sim+eng')  # 支持中英文
        if text.strip() == "":
            st.warning("未识别到文字，请尝试清晰图片或更换语言设置。")
        else:
            st.success("识别完成 ✅")
            st.text_area("识别结果", text, height=300)
    except Exception as e:
        st.error(f"OCR识别失败：{e}")