import streamlit as st

def set_premium_ui():
    """Injects custom CSS to give the application a premium look and feel."""
    st.markdown(
        """
        <style>
        /* Main background and text */
        .stApp {
            background-color: #0E1117;
            color: #E0E6ED;
            font-family: 'Inter', sans-serif;
        }
        
        /* Sidebar styling */
        section[data-testid="stSidebar"] {
            background-color: #1A1C23;
            border-right: 1px solid #2D3748;
        }
        
        /* Headers */
        h1, h2, h3, h4, h5, h6 {
            color: #FFFFFF;
            font-weight: 600;
        }
        
        h1 {
            background: -webkit-linear-gradient(45deg, #FF6B6B, #4ECDC4);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            padding-bottom: 10px;
        }

        /* Metric styling */
        div[data-testid="stMetricValue"] {
            color: #4ECDC4;
            font-size: 2.5rem;
            font-weight: 700;
        }
        div[data-testid="stMetricDelta"] {
            color: #FFB8B8;
        }
        
        /* Buttons container */
        .stButton>button {
            background: linear-gradient(135deg, #4ECDC4 0%, #556270 100%);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0.5rem 1rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(78, 205, 196, 0.3);
            border: none;
            color: white;
        }

        /* Cards/Containers */
        div[data-testid="stVerticalBlock"] div.element-container {
            border-radius: 12px;
        }
        
        /* Success/Alert boxes */
        .stAlert {
            border-radius: 8px;
            border: none;
        }
        
        /* DataFrame/Table styling */
        .stDataFrame {
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        }
        
        /* Custom progress bar */
        .stProgress .st-bo {
            background-color: #4ECDC4;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
