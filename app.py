import streamlit as st #type: ignore
import base64
from pathlib import Path
from utils.language_handler import language_selector, get_current_language
from utils.content import get_content

from utils.language_handler import language_selector, get_current_language
from utils.content import get_content
from components.chatbot import render_chatbot

# Page configuration
st.set_page_config(
    page_title="Leonardo Di Caterina - Data Science Portfolio",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
with open("assets/styles/custom.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    
# Language selector
current_language = language_selector()

# Render chatbot component
render_chatbot(current_language)

# Helper function to load and encode images
@st.cache_data
def get_base64_encoded_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except:
        return None

# Main header section
st.markdown(f"""
<div class="main-header">
    <h1>{get_content('name', current_language)}</h1>
    <h2>{get_content('title', current_language)}</h2>
    <p style="font-size: 1.2rem; margin-top: 1rem;">{get_content('elevator_pitch', current_language)}</p>
</div>
""", unsafe_allow_html=True)

# Main content layout
col1, col2, col3 = st.columns([2, 0.1, 1])

with col1:
    # About section
    st.header(f"👨‍💻 {get_content('about_title', current_language)}")
    st.write(get_content('about_description', current_language))
    
    # Skills section
    st.subheader(f"🛠️ {get_content('technical_skills', current_language)}")
    
    # Skills badges
    skills = get_content('skills_list', current_language)
    skills_html = ""
    for skill in skills:
        skills_html += f'<span class="skill-badge">{skill}</span>'
    
    st.markdown(skills_html, unsafe_allow_html=True)
    
    # Professional experience
    st.subheader(f"💼 {get_content('experience_title', current_language)}")
    st.write(get_content('experience_summary', current_language))
    
    # Key projects preview
    st.subheader(f"🚀 {get_content('featured_projects', current_language)}")
    
    # Project cards
    projects = get_content('projects_preview', current_language)
    for project in projects:
        # Render the project card
        st.markdown(f"""
        <div class="project-card">
            <h4>{project['title']}</h4>
            <p>{project['description']}</p>
            <p><strong>{get_content('tech_stack', current_language)}:</strong> {project['tech']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Add native page link for GP project (placed after the card markdown)
        if 'Genetic' in project['title'] or 'Programmazione' in project['title'] or 'Génétique' in project['title'] or 'Genética' in project['title']:
            st.page_link("pages/gen_alg_page.py", label="Open Playground ▶", icon="🧬")

with col3:
    # Profile image placeholder
    st.markdown("### 📸 Profile")
    
    # Placeholder for profile image
    profile_image_path = "assets/images/profile_photo.jpg"
    if Path(profile_image_path).exists():
        st.image(profile_image_path, width=300)
    else:
        st.info(get_content('add_profile_image', current_language))
    
    # Contact information
    st.markdown(f"""
    <div class="contact-info">
        <h3>📞 {get_content('contact_title', current_language)}</h3>
        <p><strong>📧 Email:</strong> leonardo.dicaterina@example.com</p>
        <p><strong>💼 LinkedIn:</strong> <a href="https://linkedin.com/in/leonardodicaterina">linkedin.com/in/leonardodicaterina</a></p>
        <p><strong>🐙 GitHub:</strong> <a href="https://github.com/leonardodicaterina">github.com/leonardodicaterina</a></p>
        <p><strong>📍 Location:</strong> {get_content('location', current_language)}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Resume download
    st.markdown("---")
    
    resume_path = f"assets/resume/resume_{current_language}.pdf"
    if Path(resume_path).exists():
        with open(resume_path, "rb") as pdf_file:
            st.download_button(
                label=f"📄 {get_content('download_resume', current_language)}",
                data=pdf_file.read(),
                file_name=f"Leonardo_DiCaterina_Resume_{current_language.upper()}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
    else:
        st.button(
            f"📄 {get_content('download_resume', current_language)}", 
            disabled=True,
            help=get_content('resume_coming_soon', current_language),
            use_container_width=True
        )
    
    # Languages spoken
    st.markdown("---")
    st.subheader(f"🌐 {get_content('languages_spoken', current_language)}")
    
    languages_info = get_content('language_proficiency', current_language)
    for lang_info in languages_info:
        st.write(f"**{lang_info['language']}:** {lang_info['level']}")
    
    # Quick stats
    st.markdown("---")
    st.subheader(f"📊 {get_content('quick_stats', current_language)}")
    
    stats = get_content('stats', current_language)
    for stat in stats:
        st.metric(stat['label'], stat['value'])

# Call to action section
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; padding: 2rem; background: #f8f9fa; border-radius: 10px;">
    <h3>{get_content('cta_title', current_language)}</h3>
    <p>{get_content('cta_description', current_language)}</p>
</div>
""", unsafe_allow_html=True)

# Navigation hint
st.markdown("---")
# Navigation hint
st.markdown("---")
st.markdown(f"**{get_content('navigation_hint', current_language)}**")

# Stack navigation links vertically
st.write(f"🐾 {get_content('nav_animal_classifier', current_language)}")
# When you create the animal classifier page, add:
# st.page_link("pages/animal_classifier.py", label="Go to classifier", icon="🐾")

st.write(f"💭 {get_content('nav_sentiment_analysis', current_language)}")
# When you create the sentiment page, add:
# st.page_link("pages/sentiment_analysis.py", label="Go to sentiment", icon="💭")

st.page_link("pages/gen_alg_page.py", label=get_content('nav_gp_framework', current_language), icon="🧬")

st.write(f"⚡ {get_content('nav_code_playground', current_language)}")
# When you create the code playground page, add:
# st.page_link("pages/code_playground.py", label="Go to playground", icon="⚡")
