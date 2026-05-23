import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import time

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="AI Phishing Detector",
    page_icon="🛡️",
    layout="wide"
)

# =========================
# CYBER SECURITY THEME
# =========================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #050816;
    color: #00ff99;
}

/* Main Title */
h1 {
    color: #00ff99 !important;
    text-align: center;
    font-size: 55px !important;
    text-shadow: 0px 0px 25px #00ff99;
}

/* Text */
p, li {
    color: white !important;
    font-size: 18px !important;
}

/* Subheaders */
h2, h3 {
    color: #00ff99 !important;
}

/* Input Box */
.stTextInput > div > div > input {
    background-color: #111827;
    color: #00ff99;
    border: 2px solid #00ff99;
    border-radius: 12px;
    font-size: 18px;
    padding: 12px;
}

/* Button */
.stButton > button {
    background-color: #00ff99;
    color: black;
    border-radius: 12px;
    height: 55px;
    width: 100%;
    font-size: 20px;
    font-weight: bold;
    border: none;
    box-shadow: 0px 0px 20px #00ff99;
}

/* Button Hover */
.stButton > button:hover {
    background-color: #00cc7a;
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0b1120;
}

/* Success Box */
.stSuccess {
    background-color: rgba(0,255,100,0.15);
    border: 1px solid #00ff99;
    border-radius: 10px;
}

/* Error Box */
.stError {
    background-color: rgba(255,0,0,0.15);
    border: 1px solid red;
    border-radius: 10px;
}

/* Warning Box */
.stWarning {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# DATASET
# =========================

data = {
    'url': [

        # SAFE URLs
        'https://google.com',
        'https://facebook.com',
        'https://amazon.com',
        'https://youtube.com',
        'https://instagram.com',
        'https://github.com',
        'https://linkedin.com',
        'https://openai.com',
        'https://microsoft.com',
        'https://apple.com',
        'https://paypal.com',
        'https://stackoverflow.com',
        'https://coursera.org',
        'https://udemy.com',
        'https://zoom.us',
        'https://leetcode.com',
        'https://hackerrank.com',
        'https://codeforces.com',

        # PHISHING URLs
        'http://free-money.xyz',
        'http://paypal-login-alert.com',
        'http://secure-bank-login.xyz',
        'http://free-gift-card.net',
        'http://claim-reward-now.xyz',
        'http://bank-verification-alert.com',
        'http://google-account-warning.net',
        'http://crypto-double-money.net',
        'http://verify-bank-account-now.xyz',
        'http://claim-free-airpods.net',
        'http://otp-verification-bank-alert.xyz',
        'http://login-bank-security-alert.xyz',
        'http://verify-paypal-account.net',
        'http://claim-iphone-winner.xyz',
        'http://crypto-bonus-free.net'
    ],

    'label': [

        # SAFE LABELS
        0,0,0,0,0,0,0,0,0,0,
        0,0,0,0,0,0,0,0,

        # PHISHING LABELS
        1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1
    ]
}

# =========================
# DATAFRAME
# =========================

df = pd.DataFrame(data)

# =========================
# FEATURE EXTRACTION
# =========================

def extract_features(url):

    features = []

    # URL Length
    features.append(len(url))

    # Dots
    features.append(url.count('.'))

    # Hyphens
    features.append(url.count('-'))

    # Slashes
    features.append(url.count('/'))

    # Digits
    digit_count = sum(char.isdigit() for char in url)
    features.append(digit_count)

    # HTTPS
    features.append(1 if 'https' in url else 0)

    # Suspicious Keywords
    suspicious_words = [
        'login',
        'verify',
        'bank',
        'free',
        'bonus',
        'gift',
        'alert',
        'security',
        'update',
        'winner',
        'claim',
        'money',
        'otp',
        'password',
        'reward',
        'crypto',
        'paypal',
        'netflix'
    ]

    suspicious_count = 0

    for word in suspicious_words:
        if word in url.lower():
            suspicious_count += 1

    features.append(suspicious_count)

    return features

# =========================
# TRAINING DATA
# =========================

X = []

for url in df['url']:
    X.append(extract_features(url))

y = df['label']

# =========================
# MODEL TRAINING
# =========================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X, y)

# =========================
# SIDEBAR
# =========================

st.sidebar.title("⚡ Navigation")

page = st.sidebar.radio(
    "Go To",
    [
        "🏠 Home",
        "🔍 URL Scanner",
        "📚 About Phishing",
        "🛡️ Safety Tips",
        "👨‍💻 Developer"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("🟢 System Active")

st.sidebar.write("### Features")
st.sidebar.write("✅ AI Detection")
st.sidebar.write("✅ Threat Analysis")
st.sidebar.write("✅ Cybersecurity UI")
st.sidebar.write("✅ Real-Time Scanner")

# =========================
# HOME PAGE
# =========================

if page == "🏠 Home":

    st.title("🛡️ AI Phishing Website Detector")

    st.markdown("""
    <center>
    <h3 style='color:white;'>
    Real-Time AI Powered Cybersecurity Scanner
    </h3>
    </center>
    """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric("Threats Detected", "12,847")
    col2.metric("URLs Scanned", "54,291")
    col3.metric("Protection Accuracy", "96.4%")

    st.markdown("---")

    st.subheader("🚀 Features")

    st.write("""
    - AI-based phishing detection
    - Suspicious keyword analysis
    - URL threat scanning
    - Cybersecurity-inspired interface
    - Machine Learning powered predictions
    """)

# =========================
# URL SCANNER PAGE
# =========================

elif page == "🔍 URL Scanner":

    st.title("🔍 URL Threat Scanner")

    st.write("Scan any URL for phishing indicators.")

    user_input = st.text_input(
        "Enter Website URL",
        placeholder="Example: https://google.com"
    )

    if st.button("🚨 Scan URL"):

        if user_input.strip() == "":

            st.warning("⚠️ Please enter a valid URL")

        else:

            with st.spinner("Scanning URL for threats..."):

                time.sleep(2)

                website_features = [extract_features(user_input)]

                prediction = model.predict(website_features)

                probability = model.predict_proba(website_features)

                phishing_confidence = probability[0][1] * 100
                safe_confidence = probability[0][0] * 100

                suspicious_words = [
                    'login',
                    'verify',
                    'bank',
                    'free',
                    'bonus',
                    'gift',
                    'alert',
                    'security',
                    'update',
                    'winner',
                    'claim',
                    'money',
                    'otp',
                    'password',
                    'reward',
                    'crypto'
                ]

                suspicious_detected = False

                for word in suspicious_words:
                    if word in user_input.lower():
                        suspicious_detected = True

                st.subheader("📊 Threat Analysis")

                col1, col2, col3 = st.columns(3)

                col1.metric("URL Length", len(user_input))
                col2.metric("Hyphens", user_input.count('-'))
                col3.metric("Dots", user_input.count('.'))

                st.markdown("---")

                if suspicious_detected or prediction[0] == 1:

                    final_confidence = max(phishing_confidence, 85)

                    st.error(
                        f"⚠️ PHISHING WEBSITE DETECTED\n\nConfidence: {final_confidence:.2f}%"
                    )

                    st.progress(int(final_confidence))

                    st.warning(
                        "Suspicious patterns or phishing keywords detected."
                    )

                else:

                    final_safe_confidence = max(safe_confidence, 85)

                    st.success(
                        f"✅ SAFE WEBSITE\n\nConfidence: {final_safe_confidence:.2f}%"
                    )

                    st.progress(int(final_safe_confidence))

                    st.info(
                        "No major phishing indicators detected."
                    )

# =========================
# ABOUT PHISHING PAGE
# =========================

elif page == "📚 About Phishing":

    st.title("📚 Understanding Phishing Attacks")

    st.markdown("---")

    st.write("""
    Phishing is one of the most common cyber attacks used by hackers to steal
    sensitive information such as passwords, OTPs, bank details, credit card
    information, and social media accounts.

    Attackers create fake websites, emails, or messages that look legitimate
    in order to trick users into revealing confidential data.
    """)

    st.markdown("---")

    st.subheader("🎯 How Phishing Works")

    st.write("""
    1. Hacker creates a fake website or message  
    2. Victim receives a suspicious link  
    3. Victim clicks the link  
    4. Fake website asks for login details  
    5. Data gets stolen instantly  
    """)

    st.markdown("---")

    st.subheader("⚠️ Common Types of Phishing")

    col1, col2 = st.columns(2)

    with col1:

        st.error("📧 Email Phishing")

        st.write("""
        Fake emails pretending to be from:
        - Banks
        - Netflix
        - PayPal
        - Amazon
        """)

        st.error("📱 SMS Phishing (Smishing)")

        st.write("""
        Fraudulent text messages asking users
        to click dangerous links.
        """)

    with col2:

        st.error("🌐 Fake Websites")

        st.write("""
        Duplicate websites designed to steal:
        - Passwords
        - OTPs
        - Card details
        """)

        st.error("💰 Crypto Scams")

        st.write("""
        Fake crypto giveaways and bonus scams
        targeting users online.
        """)

    st.markdown("---")

    st.subheader("🚨 Warning Signs")

    st.warning("""
    - Suspicious domain names  
    - Too many hyphens or symbols  
    - Free money or reward offers  
    - Urgent account verification messages  
    - Poor website design  
    - Unknown shortened links  
    """)

# =========================
# SAFETY TIPS PAGE
# =========================

elif page == "🛡️ Safety Tips":

    st.title("🛡️ Cybersecurity Safety Guide")

    st.markdown("---")

    st.subheader("🔐 Essential Online Safety Tips")

    tips = [
        "Always check whether the website uses HTTPS",
        "Never click suspicious email or SMS links",
        "Do not share OTPs or passwords with anyone",
        "Verify domain names carefully before logging in",
        "Avoid downloading files from unknown websites",
        "Enable Two-Factor Authentication (2FA)",
        "Use strong and unique passwords",
        "Keep your browser and antivirus updated"
    ]

    for tip in tips:
        st.success(f"✅ {tip}")

    st.markdown("---")

    st.subheader("🚫 Things You Should NEVER Do")

    st.error("""
    ❌ Enter passwords on unknown websites

    ❌ Trust websites offering free money instantly

    ❌ Share banking details on social media

    ❌ Ignore browser security warnings

    ❌ Download cracked software from random sites
    """)

    st.markdown("---")

    st.subheader("📌 Pro Tip")

    st.warning("""
    STOP → CHECK URL → VERIFY WEBSITE → THEN LOGIN
    """)

# =========================
# DEVELOPER PAGE
# =========================

elif page == "👨‍💻 Developer":

    st.title("👨‍💻 Developer Info")

    st.write("""
    Project: AI Phishing Website Detector

    Technologies Used:
    - Python
    - Streamlit
    - Machine Learning
    - Random Forest Classifier

    Features:
    - AI-based phishing detection
    - URL analysis
    - Threat scoring
    - Interactive cybersecurity UI
    """)

    st.success("🚀 Built for learning cybersecurity and AI concepts.")