from pathlib import Path
import streamlit as st

ROOT = Path(__file__).parent
IMG = ROOT / "images"

# EDIT THESE DETAILS BEFORE PUBLISHING
BUSINESS_NAME = "Sattva Yoga Studio"
TRAINER_NAME = "Your Yoga Trainer"
TAGLINE = "Find your balance. Build your strength. Live mindfully."
WHATSAPP_NUMBER = "91XXXXXXXXXX"  # Country code + number, digits only
WHATSAPP_MESSAGE = "Hello! I would like to know more about your yoga classes and consultation."
INSTAGRAM_URL = "https://www.instagram.com/your_username"
FACEBOOK_URL = "https://www.facebook.com/your_page"
YOUTUBE_URL = "https://www.youtube.com/@your_channel"
EMAIL = "hello@example.com"
PHONE_DISPLAY = "+91 XXXXX XXXXX"
LOCATION = "Your City, India"

st.set_page_config(page_title=f"{BUSINESS_NAME} | Yoga & Wellness", page_icon="🧘", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
:root { --forest:#294b3a; --sage:#dfe9d9; --gold:#c6a66b; --cream:#faf8f1; --ink:#26352c; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; color:var(--ink); }
.stApp { background:var(--cream); }
.block-container { padding-top:1.2rem; max-width:1180px; }
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:var(--forest); }
.hero { background:linear-gradient(115deg,#e8efe3 0%,#f5f0e4 100%); padding:3rem 3rem; border-radius:26px; border:1px solid #e0e6d9; }
.eyebrow { color:#71856d; text-transform:uppercase; letter-spacing:2px; font-size:.78rem; font-weight:700; }
.hero h1 { font-size:3.1rem; line-height:1.12; margin:.5rem 0 1rem; }
.hero p { font-size:1.08rem; color:#58675b; max-width:620px; }
.section-kicker { color:#9b8050; text-transform:uppercase; letter-spacing:2px; font-size:.76rem; font-weight:700; }
.service-card { background:#fff; border:1px solid #e9e9df; border-radius:18px; padding:1rem; height:100%; }
.service-card h3 { font-size:1.25rem; margin:.6rem 0 .3rem; }
.service-card p { color:#647066; font-size:.94rem; }
.info-panel { background:#294b3a; color:#f8f5eb; border-radius:22px; padding:2rem; }
.info-panel h2 { color:#f8f5eb !important; }
.small-note { color:#758176; font-size:.82rem; }
div.stButton > button { background:#294b3a; color:white; border:0; border-radius:30px; padding:.65rem 1.35rem; font-weight:700; }
div.stButton > button:hover { background:#3d684f; color:white; border:0; }
a { color:#294b3a; }
footer {visibility:hidden;}
@media(max-width:700px){ .hero{padding:1.5rem;} .hero h1{font-size:2.2rem;} }
</style>
""", unsafe_allow_html=True)

def wa_link(message=WHATSAPP_MESSAGE):
    import urllib.parse
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={urllib.parse.quote(message)}"

def local_image(name, width=None):
    path = IMG / name
    if path.exists():
        st.image(str(path), use_container_width=(width is None), width=width)
    else:
        st.info(f"Add {name} to the images folder.")

# Header
h1, h2 = st.columns([1, 5])
with h1:
    if (IMG / "yoga_logo.png").exists():
        st.image(str(IMG / "yoga_logo.png"), width=90)
with h2:
    st.markdown(f"### {BUSINESS_NAME}")
    st.caption("YOGA • BREATHWORK • MINDFUL LIVING")

st.markdown("---")

# Hero
left, right = st.columns([1.05, 1], gap="large", vertical_alignment="center")
with left:
    st.markdown(f"""
    <div class="hero">
      <div class="eyebrow">WELCOME TO {BUSINESS_NAME.upper()}</div>
      <h1>{TAGLINE}</h1>
      <p>Personalised yoga sessions designed to help you improve flexibility, build strength, manage everyday stress and create a healthier routine — at your pace.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    cta1, cta2 = st.columns(2)
    with cta1:
        st.link_button("Book a free discovery call", wa_link("Hello! I would like to book a discovery call about yoga sessions."), use_container_width=True)
    with cta2:
        st.link_button("Explore services ↓", "#our-services", use_container_width=True)
with right:
    local_image("hero_yoga.png")

st.write("")
st.markdown('<div class="section-kicker">YOUR WELLNESS JOURNEY</div>', unsafe_allow_html=True)
st.header("Yoga that meets you where you are")
st.write("Whether you are a complete beginner or looking to deepen your practice, sessions are adapted to your experience, comfort and goals.")
a,b,c = st.columns(3)
for col, number, title, desc in [
    (a,"01","Move with confidence","Build mobility, balance and functional strength through guided practice."),
    (b,"02","Make space to breathe","Use breathwork and relaxation to support calm, focus and better daily routines."),
    (c,"03","Stay consistent","Get practical guidance and a supportive plan that fits your lifestyle.")
]:
    with col:
        st.markdown(f"""<div class="service-card"><div class="section-kicker">{number}</div><h3>{title}</h3><p>{desc}</p></div>""",unsafe_allow_html=True)

st.write("")
st.markdown('<div id="our-services"></div>', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">CLASSES & SERVICES</div>', unsafe_allow_html=True)
st.header("Choose the practice that feels right")
services = [
    ("yoga_personal.png","Personal Yoga Training","One-to-one sessions tailored to your level, goals and schedule."),
    ("yoga_group.png","Group Yoga Classes","Friendly group sessions to practise, learn and stay motivated."),
    ("yoga_meditation.png","Meditation & Breathwork","Guided breathing, mindfulness and relaxation practices."),
]
cols = st.columns(3, gap="large")
for col, (image, title, desc) in zip(cols, services):
    with col:
        st.markdown('<div class="service-card">', unsafe_allow_html=True)
        local_image(image)
        st.markdown(f"### {title}")
        st.write(desc)
        st.link_button("Enquire on WhatsApp", wa_link(f"Hello! I am interested in {title}."), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

st.write("")
l,r = st.columns([1,1], gap="large")
with l:
    st.markdown('<div class="section-kicker">PERSONAL GUIDANCE</div>', unsafe_allow_html=True)
    st.header("Book a consultation")
    st.write("Not sure which class is right for you? Share a few details and the trainer can help you understand the available options.")
    with st.form("consultation_form"):
        name = st.text_input("Your name *")
        phone = st.text_input("Phone / WhatsApp number")
        goal = st.selectbox("What would you like support with?", ["General fitness & flexibility","Stress management","Beginner yoga guidance","Strength & balance","Meditation & breathwork","Other"])
        timing = st.selectbox("Preferred session format", ["Online","In-person","Either"])
        message = st.text_area("Anything else the trainer should know?")
        submitted = st.form_submit_button("Request consultation")
    if submitted:
        if not name.strip():
            st.error("Please enter your name.")
        else:
            import urllib.parse
            text = f"Yoga consultation request%0AName: {name}%0APhone: {phone}%0AGoal: {goal}%0AFormat: {timing}%0AMessage: {message}"
            st.success("Your request is ready. Continue in WhatsApp to send it.")
            st.link_button("Send request on WhatsApp", f"https://wa.me/{WHATSAPP_NUMBER}?text={urllib.parse.quote(text)}")
with r:
    st.markdown("""
    <div class="info-panel">
      <div class="section-kicker" style="color:#d7bd82">A GOOD PLACE TO BEGIN</div>
      <h2>Small steps. Steady practice. Meaningful progress.</h2>
      <p>Tell us about your goals, experience and preferred schedule. We will help you find a suitable starting point.</p>
      <p>✓ Beginner-friendly guidance<br>✓ Personalised session options<br>✓ Online and in-person enquiries<br>✓ Friendly consultation</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.markdown("**Trainer:** " + TRAINER_NAME)
    st.markdown("**Location:** " + LOCATION)
    st.markdown("**Phone:** " + PHONE_DISPLAY)
    st.markdown("**Email:** " + EMAIL)

st.write("")
st.markdown("---")
f1,f2 = st.columns([2,1])
with f1:
    st.markdown(f"### {BUSINESS_NAME}")
    st.write("Make mindful movement part of your everyday life.")
    st.caption(f"© {BUSINESS_NAME}. All rights reserved.")
with f2:
    st.markdown("**Connect with us**")
    st.markdown(f"[Instagram]({INSTAGRAM_URL})  ·  [Facebook]({FACEBOOK_URL})  ·  [YouTube]({YOUTUBE_URL})")
    st.link_button("Chat on WhatsApp", wa_link(), use_container_width=True)

st.markdown(
    f'<a href="{wa_link()}" target="_blank" style="position:fixed;right:22px;bottom:22px;background:#25D366;color:white;padding:13px 19px;border-radius:40px;text-decoration:none;font-weight:700;box-shadow:0 4px 16px #0002;z-index:9999;">💬 WhatsApp</a>',
    unsafe_allow_html=True
)
