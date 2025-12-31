import streamlit as st

# Set page title
st.set_page_config(page_title="Happy New Year!")

# Header and Instructions
st.title("🎉 Happy New Year, Bestie!")
st.subheader("I have two special messages for you. Pick a path:")

# Create two columns for the buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("Option A"):
        st.balloons() # This creates an animation!
        st.success("❤️ I love you! Happy New Year!")

with col2:
    if st.button("Option B"):
        st.snow() # This creates a snow animation!
        st.info("🌟 You are the most important person in my life.")