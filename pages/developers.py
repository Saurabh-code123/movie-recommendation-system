import streamlit as st

st.set_page_config(page_title="Developers", layout="wide")

st.title("👨‍💻 Developers")
st.subheader("Team ROS Executioners")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Saurabh Tripathi")
    st.write("BCA Student | AI & ML Enthusiast")

    st.markdown("[GitHub](https://github.com/)")
    st.markdown("[LinkedIn](https://linkedin.com/)")

with col2:
    st.markdown("### Mrinal Devnath")

    st.markdown(
        "[LinkedIn](https://www.linkedin.com/in/mrinal-devnath-3140b421b?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app)"
    )

    st.markdown(
        "[GitHub](https://github.com/Mrinal7862/)"
    )

st.divider()

st.success("Built with ❤️ by Team ROS Executioners")