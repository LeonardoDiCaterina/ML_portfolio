import streamlit as st #type: ignore

# Language configuration
LANGUAGES = {
    'en': {'name': '🇺🇸 English', 'flag': '🇺🇸'},
    'it': {'name': '🇮🇹 Italiano', 'flag': '🇮🇹'},
    'fr': {'name': '🇫🇷 Français', 'flag': '🇫🇷'},
    'es': {'name': '🇪🇸 Español', 'flag': '🇪🇸'}
}

def language_selector():
    """Language selector widget in sidebar"""
    # Initialize session state
    if 'language' not in st.session_state:
        st.session_state.language = 'en'
    
    # Create language selector in sidebar
    with st.sidebar:
        st.markdown("---")
        st.subheader("🌐 Language")
        
        # Language buttons in a 2x2 grid
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🇺🇸 EN", key="lang_en", use_container_width=True):
                st.session_state.language = 'en'
                st.rerun()
            if st.button("🇫🇷 FR", key="lang_fr", use_container_width=True):
                st.session_state.language = 'fr'
                st.rerun()
        
        with col2:
            if st.button("🇮🇹 IT", key="lang_it", use_container_width=True):
                st.session_state.language = 'it'
                st.rerun()
            if st.button("🇪🇸 ES", key="lang_es", use_container_width=True):
                st.session_state.language = 'es'
                st.rerun()
        
        # Show current language
        current_lang = LANGUAGES[st.session_state.language]['name']
        st.info(f"Current: {current_lang}")
    
    return st.session_state.language

def get_current_language():
    """Get current selected language"""
    return st.session_state.get('language', 'en')