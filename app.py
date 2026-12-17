import os
import re
from urllib.parse import quote

import streamlit as st


st.set_page_config(
    page_title="Aangan Studio | Thoughtful interiors, Bangalore",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #263b32;
        --muted: #78827a;
        --cream: #f7f6f0;
        --lime: #d7ed9f;
        --line: #e4e6dc;
    }
    html { scroll-behavior: smooth; }
    .stApp { background: var(--cream); color: var(--ink); }
    .stApp, button, input, textarea, select {
        font-family: 'DM Sans', sans-serif;
    }
    [data-testid="stHeader"] { background: transparent; height: 0; }
    [data-testid="stToolbar"], #MainMenu, footer { display: none; }
    .block-container { max-width: 1440px; padding: 0 4.2rem 2rem; }
    .nav {
        min-height: 100px; display: flex; align-items: center;
        justify-content: space-between; gap: 2rem;
    }
    a.brand, a.brand:visited, a.brand:hover { display: flex; align-items: center; gap: 10px; text-decoration: none !important; color: var(--ink) !important; }
    .brand-icon { font-size: 34px; line-height: 1; color: #536f50; }
    .brand-name { font-family: 'Manrope', sans-serif; font-size: 22px; font-weight: 800; letter-spacing: -1.4px; line-height: 1; }
    .brand-name small { display: block; font-size: 8px; letter-spacing: 3px; margin-top: 5px; font-weight: 700; }
    .nav-links { display: flex; align-items: center; gap: 36px; }
    .nav-links a { color: #48594e; text-decoration: none; font-size: 12px; font-weight: 600; transition: color .2s; }
    .nav-links a:hover { color: #91aa63; }
    .nav-cta { border: 1px solid #acb7a7; border-radius: 30px; padding: 13px 20px; }
    .nav-cta span { padding-left: 15px; }
    .hero {
        position: relative; overflow: hidden; min-height: 585px; border-radius: 5px;
        background: linear-gradient(90deg, rgba(20,35,27,.73) 0%, rgba(20,35,27,.35) 49%, rgba(20,35,27,.03) 100%),
        url('https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=2400&q=85') center 53% / cover;
        display: flex; align-items: center; color: white;
    }
    .hero-content { padding: 75px 7%; max-width: 780px; animation: rise .9s ease both; }
    .eyebrow { font-size: 10px; font-weight: 700; letter-spacing: 2.4px; text-transform: uppercase; }
    .hero .eyebrow { display: flex; align-items: center; gap: 11px; color: #e4edda; }
    .dot { width: 7px; height: 7px; display: inline-block; border-radius: 50%; background: #d5ef9e; box-shadow: 0 0 0 5px #d5ef9e33; }
    h1, h2, h3, p { margin: 0; }
    .hero h1 {
        font-family: 'Manrope', sans-serif; font-size: clamp(48px, 5.2vw, 76px);
        line-height: 1.08; letter-spacing: -4px; font-weight: 500; margin: 30px 0 22px;
    }
    .hero h1 em { font-family: Georgia, serif; font-weight: 400; }
    .hero-copy { max-width: 410px; font-size: 15px; line-height: 1.8; color: #f0f2e9; }
    .button-light {
        display: inline-flex; gap: 40px; align-items: center; margin-top: 32px;
        padding: 17px 22px; background: var(--lime); border-radius: 3px;
        color: #2c4030 !important; text-decoration: none !important; font-size: 12px; font-weight: 700;
        transition: transform .25s, background .25s;
    }
    .button-light:hover { transform: translateY(-3px); background: #e4f6b8; }
    .hero-index { position: absolute; right: 38px; bottom: 35px; display: flex; align-items: center; gap: 12px; font-size: 10px; letter-spacing: 1px; }
    .hero-index i { display: block; width: 55px; height: 1px; background: #ffffffa6; }
    .hero-bottom { display: flex; justify-content: space-between; padding: 18px 0; border-bottom: 1px solid var(--line); color: #899187; font-size: 10px; letter-spacing: .3px; }
    .hero-bottom strong { color: #526659; font-weight: 600; }
    .intro { padding: 105px 0 88px; display: grid; grid-template-columns: 1fr 1.65fr; gap: 12%; }
    .section-label { color: #82966d; display: flex; align-items: center; gap: 10px; }
    .section-label:before { content: ''; width: 25px; height: 1px; background: #a7ba89; }
    .intro h2, .section-heading h2, .contact-title {
        font-family: 'Manrope', sans-serif; font-weight: 500; letter-spacing: -2px;
        font-size: clamp(33px, 3.2vw, 48px); line-height: 1.22;
    }
    .intro h2 em, .section-heading h2 em, .contact-title em { font-family: Georgia, serif; font-weight: 400; color: #829b70; }
    .intro p { color: #7b847a; font-size: 14px; line-height: 1.9; margin-top: 24px; max-width: 565px; }
    .work { padding: 30px 0 100px; }
    .section-heading { display: flex; justify-content: space-between; align-items: end; gap: 20px; margin-bottom: 34px; }
    .section-heading h2 { margin-top: 19px; }
    .section-note { color: #8d978b; max-width: 225px; font-size: 12px; line-height: 1.7; }
    .project-grid { display: grid; grid-template-columns: 1.25fr 1fr 1fr; gap: 18px; }
    .project { min-width: 0; }
    .project-image { height: 340px; overflow: hidden; background: #e5e8dc; }
    .project-image img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .7s ease; }
    .project:hover img { transform: scale(1.055); }
    .project-meta { display: flex; justify-content: space-between; gap: 10px; align-items: start; padding-top: 18px; }
    .project h3 { font-family: 'Manrope', sans-serif; font-size: 16px; font-weight: 600; letter-spacing: -.4px; }
    .project p { margin-top: 7px; color: #90998e; font-size: 11px; }
    .project-arrow { font-size: 20px; color: #84987a; }
    .services { background: #e8eee1; padding: 76px 7%; margin: 0 -4.2rem; }
    .services-top { display: flex; justify-content: space-between; align-items: end; gap: 20px; margin-bottom: 42px; }
    .services-top h2 { font-family: 'Manrope', sans-serif; font-size: clamp(32px, 3vw, 44px); font-weight: 500; letter-spacing: -2px; margin-top: 18px; }
    .services-top p { color: #788a78; font-size: 13px; max-width: 270px; line-height: 1.7; }
    .service-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 28px; }
    .service { border-top: 1px solid #bfceba; padding-top: 23px; }
    .service-number { color: #91a488; font-size: 11px; }
    .service h3 { margin: 34px 0 12px; font-size: 16px; font-weight: 600; }
    .service p { color: #7c8b7b; font-size: 12px; line-height: 1.8; }
    .process { padding: 100px 0; display: grid; grid-template-columns: 1fr 1fr; gap: 9%; align-items: center; }
    .process-image { height: 490px; overflow: hidden; }
    .process-image img { width: 100%; height: 100%; object-fit: cover; }
    .process-content h2 { font-family: 'Manrope', sans-serif; font-size: clamp(32px, 3vw, 46px); line-height: 1.2; font-weight: 500; letter-spacing: -2px; margin: 20px 0 20px; }
    .process-content > p { color: #818d80; font-size: 13px; line-height: 1.9; max-width: 450px; }
    .step { display: grid; grid-template-columns: 45px 1fr; gap: 10px; border-top: 1px solid var(--line); padding: 19px 0; }
    .step:first-of-type { margin-top: 28px; }
    .step span { color: #a1af9b; font-size: 11px; }
    .step h3 { font-size: 14px; font-weight: 600; }
    .step p { color: #8d978b; font-size: 12px; line-height: 1.7; margin-top: 5px; }
    .contact-intro { padding-top: 35px; border-top: 1px solid var(--line); }
    .contact-title { margin: 20px 0 14px; }
    .contact-copy { color: #7c887c; font-size: 13px; line-height: 1.8; margin-bottom: 25px; }
    .stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div { background: #fff !important; border-radius: 3px !important; }
    .stButton > button, .stDownloadButton > button { border-radius: 3px; background: #334e3c; color: white; border: 0; padding: .65rem 1.3rem; }
    .stButton > button:hover, .stDownloadButton > button:hover { background: #526c50; color: white; }
    .footer { margin-top: 90px; border-top: 1px solid var(--line); padding: 28px 0 10px; display: flex; justify-content: space-between; color: #939c90; font-size: 11px; }
    .footer strong { color: #536858; font-size: 13px; }
    @keyframes rise { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
    @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important; transition-duration: .01ms !important; scroll-behavior: auto !important; } }
    @media (max-width: 800px) {
        .block-container { padding: 0 1.25rem 2rem; }
        .nav { min-height: 80px; }
        .nav-links { gap: 12px; }
        .nav-links a:not(.nav-cta) { display: none; }
        .hero { min-height: 550px; background-position: 60% center; }
        .hero-content { padding: 55px 8%; }
        .hero h1 { font-size: 50px; letter-spacing: -2.5px; }
        .hero-index { right: 20px; bottom: 20px; }
        .hero-bottom { gap: 15px; }
        .intro { grid-template-columns: 1fr; gap: 24px; padding: 75px 0 55px; }
        .section-heading { align-items: start; flex-direction: column; }
        .project-grid { grid-template-columns: 1fr; gap: 30px; }
        .project-image { height: 300px; }
        .work { padding-bottom: 70px; }
        .services { margin: 0 -1.25rem; padding: 65px 1.25rem; }
        .services-top { align-items: start; flex-direction: column; }
        .service-grid { grid-template-columns: 1fr 1fr; gap: 30px 20px; }
        .service h3 { margin-top: 22px; }
        .process { grid-template-columns: 1fr; gap: 40px; padding: 70px 0; }
        .process-image { height: 350px; }
        .footer { gap: 15px; flex-wrap: wrap; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <nav class="nav">
        <a class="brand" href="#home" aria-label="Aangan Studio home">
            <span class="brand-icon">✳</span>
            <span class="brand-name">aangan<small>INTERIOR STUDIO</small></span>
        </a>
        <div class="nav-links">
            <a href="#about">Our story</a>
            <a href="#work">Our work</a>
            <a href="#services">What we do</a>
            <a href="#process">The process</a>
            <a class="nav-cta" href="#contact">Let's talk <span>↗</span></a>
        </div>
    </nav>
    <main>
    <section class="hero" id="home">
        <div class="hero-content">
            <div class="eyebrow"><span class="dot"></span> INTERIOR DESIGN STUDIO · BANGALORE</div>
            <h1>Spaces that feel<br>like <em>you.</em></h1>
            <p class="hero-copy">Thoughtfully designed homes for the way you live, slow down, and come together.</p>
            <a class="button-light" href="#contact">Let's create your space <span>↗</span></a>
        </div>
        <div class="hero-index"><span>01</span><i></i><span>THE ART OF LIVING WELL</span></div>
    </section>
    <div class="hero-bottom"><span>DESIGNED WITH INTENTION. MADE FOR LIVING.</span><strong>Rooted in Bangalore, made for you. ↗</strong></div>

    <section class="intro" id="about">
        <div class="section-label eyebrow">A LITTLE ABOUT US</div>
        <div>
            <h2>Beautiful spaces.<br><em>Even better stories.</em></h2>
            <p>Home is more than the place you live. It's the morning light, the conversations that linger, and the little corners that are entirely yours. At Aangan, we bring thoughtful design and everyday living together to create spaces that feel just right.</p>
        </div>
    </section>

    <section class="work" id="work">
        <div class="section-heading">
            <div><div class="section-label eyebrow">A GLIMPSE INTO OUR WORLD</div><h2>Spaces to <em>inspire.</em></h2></div>
            <p class="section-note">A little inspiration for all the beautiful possibilities ahead.</p>
        </div>
        <div class="project-grid">
            <article class="project">
                <div class="project-image"><img src="https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1000&q=85" alt="Warm, neutral living room with contemporary furnishings" loading="lazy"></div>
                <div class="project-meta"><div><h3>The art of unwinding</h3><p>LIVING ROOM · DESIGN INSPIRATION</p></div><span class="project-arrow">↗</span></div>
            </article>
            <article class="project">
                <div class="project-image"><img src="https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?auto=format&fit=crop&w=900&q=85" alt="Minimal kitchen with warm natural materials" loading="lazy"></div>
                <div class="project-meta"><div><h3>Made for gathering</h3><p>KITCHEN · DESIGN INSPIRATION</p></div><span class="project-arrow">↗</span></div>
            </article>
            <article class="project">
                <div class="project-image"><img src="https://images.unsplash.com/photo-1616594039964-ae9021a400a0?auto=format&fit=crop&w=900&q=85" alt="Serene bedroom in a soft neutral palette" loading="lazy"></div>
                <div class="project-meta"><div><h3>A softer kind of quiet</h3><p>BEDROOM · DESIGN INSPIRATION</p></div><span class="project-arrow">↗</span></div>
            </article>
        </div>
    </section>

    <section class="services" id="services">
        <div class="services-top"><div><div class="section-label eyebrow">THOUGHTFULLY, FROM START TO FINISH</div><h2>Good design lives in the details.</h2></div><p>From the first idea to the finishing touches, we help bring your vision home.</p></div>
        <div class="service-grid">
            <article class="service"><span class="service-number">01 /</span><h3>Full home interiors</h3><p>A cohesive home, designed around your routines, your taste, and everything in between.</p></article>
            <article class="service"><span class="service-number">02 /</span><h3>Kitchen & wardrobes</h3><p>Beautifully considered, practical spaces that make every day a little more effortless.</p></article>
            <article class="service"><span class="service-number">03 /</span><h3>Renovation & styling</h3><p>Fresh perspective for the spaces you already love, with layers that make them yours.</p></article>
            <article class="service"><span class="service-number">04 /</span><h3>Design consultation</h3><p>A thoughtful starting point for your ideas, questions, materials, and possibilities.</p></article>
        </div>
    </section>

    <section class="process" id="process">
        <div class="process-image"><img src="https://images.unsplash.com/photo-1600210491892-03d54c0aaf87?auto=format&fit=crop&w=1100&q=85" alt="Inviting interior with natural textures" loading="lazy"></div>
        <div class="process-content">
            <div class="section-label eyebrow">THE AANGAN WAY</div>
            <h2>A little more personal.<br>A lot more you.</h2>
            <p>Great spaces begin with a conversation. We take the time to understand what home means to you, then shape every detail around it.</p>
            <div class="step"><span>01</span><div><h3>Tell us your story</h3><p>Share your space, your wishlist, and the way you want to live.</p></div></div>
            <div class="step"><span>02</span><div><h3>Let's imagine together</h3><p>We explore layouts, materials, and a direction that feels like you.</p></div></div>
            <div class="step"><span>03</span><div><h3>Bring it to life</h3><p>From considered details to the final layer, your space takes shape.</p></div></div>
        </div>
    </section>
    <div class="contact-intro" id="contact"><div class="section-label eyebrow">LET'S MAKE SOMETHING BEAUTIFUL</div><h2 class="contact-title">Your story starts <em>at home.</em></h2><p class="contact-copy">Have a space in mind? Tell us a little about it and create your project brief.</p></div>
    </main>
    """,
    unsafe_allow_html=True,
)

with st.form("project_brief"):
    name_col, email_col = st.columns(2)
    with name_col:
        name = st.text_input("Your name", placeholder="What should we call you?")
    with email_col:
        email = st.text_input("Your email", placeholder="you@example.com")
    location_col, project_col = st.columns(2)
    with location_col:
        location = st.text_input("Your neighbourhood", placeholder="e.g. Indiranagar, Bangalore")
    with project_col:
        project = st.selectbox(
            "What are you dreaming of?",
            ["Full home interiors", "Kitchen & wardrobes", "Renovation & styling", "Design consultation"],
        )
    details = st.text_area("Tell us about your space", placeholder="Your ideas, timeline, or anything else you'd like to share...")
    submitted = st.form_submit_button("Create my project brief ↗")

if submitted:
    if "generated_brief" in st.session_state:
        del st.session_state["generated_brief"]
    if not name.strip() or not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email.strip()):
        st.error("Please add your name and a valid email address to create your brief.")
    else:
        brief = (
            f"Name: {name.strip()}\nEmail: {email.strip()}\n"
            f"Neighbourhood: {location.strip() or 'Not provided'}\n"
            f"Project: {project}\n\nAbout the space:\n{details.strip() or 'Not provided'}"
        )
        st.session_state["generated_brief"] = brief

if "generated_brief" in st.session_state:
    recipient = os.getenv("AANGAN_CONTACT_EMAIL", "").strip()
    if recipient:
        mailto = f"mailto:{quote(recipient, safe='@')}?subject={quote('A new interior design enquiry')}&body={quote(st.session_state['generated_brief'])}"
        st.success("Your brief is ready. Open your email app to review and send it.")
        st.link_button("Open email draft ↗", mailto)
    else:
        st.info("Your brief is ready to download. No enquiry has been sent; contact details will be available when the studio launches.")
    st.download_button(
        "Download your brief",
        st.session_state["generated_brief"],
        file_name="aangan-project-brief.txt",
        mime="text/plain",
    )

st.markdown(
    """
    <div class="footer"><strong>✳ &nbsp; aangan studio</strong><span>Thoughtful spaces, made for real life.</span><span>Made with intention in Bangalore, India.</span></div>
    """,
    unsafe_allow_html=True,
)
