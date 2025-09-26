import streamlit as st

# 🎨 Set page config
st.set_page_config(page_title="Digital Birthday Card", page_icon="🎉", layout="centered")

# 🎨 Style with custom CSS for colorful look
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #ffafbd, #ffc3a0, #a1c4fd, #c2e9fb);
        animation: gradient 10s ease infinite;
        background-size: 400% 400%;
    }
    @keyframes gradient {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }
    .title {
        font-size: 50px;
        font-weight: bold;
        color: #ff007f;
        text-align: center;
        text-shadow: 2px 2px 5px #fff;
    }
    .subtitle {
        font-size: 28px;
        color: #ff6f61;
        text-align: center;
        margin-bottom: 20px;
    }
    .gift-text {
        font-size: 40px;
        color: #2b5876;
        text-align: center;
        font-weight: bold;
        margin-top: 20px;
        text-shadow: 2px 2px 5px #fff;
    }
    </style>
""", unsafe_allow_html=True)

# 🎯 Page navigation using session_state
if "page" not in st.session_state:
    st.session_state.page = "home"

# 🎨 Predefined name groups
birthday_names = [
    "Ekjot", "Mandeep", "Parveen", "Princy", "Samishka", "Khushi",
    "Simran", "Bhawna", "Shivani", "Khushboo", "Ishita", "Janvi",
    "Raman", "Amrit", "Harman", "Harmandeep Singh", "Goldy",
    "Khushan", "Khushpinder", "Harpreet", "Tarsem", "Rahul"
]

teddy_group = [
    "Ekjot", "Mandeep", "Parveen", "Princy", "Samishka", "Khushi",
    "Simran", "Bhawna", "Shivani", "Khushboo", "Ishita", "Janvi", "Raman"
]

watch_group = [
    "Tarsem", "Rahul", "Amrit", "Harman", "Harmandeep Singh",
    "Harpreet", "Khushan", "Khushpinder"
]

# 🏠 PAGE 1: Name Input Page
if st.session_state.page == "home":
    st.markdown('<div class="title">🎉 Digital Birthday Card 🎂</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Enter the birthday student\'s name below:</div>', unsafe_allow_html=True)

    name = st.text_input("Student's Name", max_chars=16, placeholder="Type here...")

    # Colorful text effect
    if name:
        colorful_name = "".join([f"<span style='color: hsl({(i*40)%360}, 80%, 50%)'>{c}</span>" for i, c in enumerate(name)])
        st.markdown(f"<h2 style='text-align:center;'>{colorful_name}</h2>", unsafe_allow_html=True)

    if st.button("Go to Birthday Page 🎈"):
        st.session_state.name = name.strip()
        st.session_state.page = "birthday"

# 🎂 PAGE 2: Birthday Greeting
elif st.session_state.page == "birthday":
    name = st.session_state.name
    if name in birthday_names:
        st.markdown(f"<div class='title'>🎉 Happy Birthday {name}! 🎂</div>", unsafe_allow_html=True)
        st.markdown("""
        <div style='text-align:center; font-size:22px; color:#4b0082; font-weight:bold;'>
        Wishing you a very happy birthday! 💖<br>
        May God always keep you happy and bless you with great success in life. ✨
        </div>
        """, unsafe_allow_html=True)

        if st.button("Go to Your Gift 🎁"):
            st.session_state.page = "gift"

    else:
        st.error("❌ This name is not in the birthday list. Please go back and enter a valid name.")
        if st.button("🔙 Back"):
            st.session_state.page = "home"

# 🎁 PAGE 3: Gift Page
elif st.session_state.page == "gift":
    name = st.session_state.name
    if name in teddy_group:
        st.markdown("<div class='gift-text'>🧸 This teddy is for you! 🧸</div>", unsafe_allow_html=True)
        st.image("teddybear.png", caption="Happy Birthday!", use_container_width=True)

    elif name in watch_group:
        st.markdown("<div class='gift-text'>⌚ This watch is for you! ⌚</div>", unsafe_allow_html=True)
        st.image("watch.png", caption="Happy Birthday!", use_container_width=True)

    else:
        st.error("❌ Gift not available for this name.")
        if st.button("🔙 Back"):
            st.session_state.page = "home"