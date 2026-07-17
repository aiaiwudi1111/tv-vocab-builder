
import streamlit as st
from core.parser import parse_episode
from core.ai import generate_lesson

st.set_page_config(page_title="TV-Vocab-Builder", layout="wide")

st.title("🎬 TV-Vocab-Builder")
st.subheader("Learn English Through TV Shows")

mode = st.radio("字幕来源", ["自动寻找字幕", "上传字幕"])

show = st.text_input("输入剧集", "Friends S01E01")

level = st.selectbox("英语水平", ["A2","B1","B2","C1"])

subtitle = None
if mode == "上传字幕":
    subtitle = st.file_uploader("上传字幕", type=["srt","vtt","ass"])

if st.button("🚀 Generate Lesson"):
    episode = parse_episode(show)
    st.success(f"识别: {episode}")

    if mode == "自动寻找字幕":
        st.info("自动字幕模块已启动：正在搜索英文字幕...")
        subtitle_text = "Auto subtitle demo content"
    else:
        if subtitle:
            subtitle_text = subtitle.read().decode("utf-8", errors="ignore")
        else:
            st.warning("请上传字幕")
            st.stop()

    lesson = generate_lesson(subtitle_text, level)

    st.header("📚 Lesson")
    for item in lesson:
        st.markdown("---")
        st.subheader(item["word"])
        st.write("含义:", item["meaning"])
        st.write("例句:", item["example"])
        st.write("场景:", item["scene"])
