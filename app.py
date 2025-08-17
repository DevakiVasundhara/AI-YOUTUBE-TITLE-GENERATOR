import streamlit as st
import openai

# ✅ OpenRouter setup


client = openai.OpenAI(
    api_key=st.secrets["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1"
)


# 🧠 Generate titles using OpenRouter (LLaMA 3)
def generate_titles(description: str):
    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[
            {"role": "system", "content": "You are a creative YouTube title generator."},
            {"role": "user", "content": f"Generate 5 catchy YouTube titles for this video:\n\n{description}"}
        ],
        max_tokens=300,
        temperature=0.7
    )
    titles_text = response.choices[0].message.content.strip()
    return [title.strip("-•0123456789. ") for title in titles_text.split("\n") if title.strip()]

# 🧠 Generate video description
def generate_description(description: str):
    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[
            {"role": "system", "content": "You are a YouTube content writer."},
            {"role": "user", "content": f"Write a compelling YouTube video description for this idea:\n\n{description}"}
        ],
        max_tokens=250,
        temperature=0.7
    )
    return response.choices[0].message.content.strip()

# 🎨 Streamlit UI
st.set_page_config(page_title="YouTube AI Helper", layout="centered")

st.title("🎬 YouTube Title & Description Generator")
st.markdown("Boost your content strategy by generating **catchy video titles** and a **compelling description** using **LLaMA-3 via OpenRouter**.")

# Input box
description = st.text_area("📝 Enter your video idea or topic:", height=150, placeholder="e.g., I tried waking up at 5AM for a week to improve productivity...")

# Generate button
if st.button("🚀 Generate Suggestions"):
    if not description.strip():
        st.warning("⚠️ Please enter a video description before generating.")
    else:
        with st.spinner("⏳ Thinking... Generating AI-powered suggestions..."):
            titles = generate_titles(description)
            video_desc = generate_description(description)

        # Display Results
        st.subheader("📌 Suggested Titles")
        for idx, title in enumerate(titles, 1):
            st.markdown(f"**{idx}. {title}**")

        st.download_button("📥 Download Titles", "\n".join(titles), file_name="titles.txt")

        st.subheader("📝 Video Description")
        st.markdown(video_desc)
        st.download_button("📥 Download Description", video_desc, file_name="video_description.txt")

# Footer
st.markdown("---")
st.caption("🚀 Powered by LLaMA-3 on OpenRouter | Made with ❤️ using Streamlit")
