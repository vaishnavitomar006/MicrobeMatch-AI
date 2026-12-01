
import streamlit as st
import pandas as pd
import plotly.express as px

from microbial_matching import (
    find_microbes,
    load_database,
    find_consortia
)

from site_assessment import assess_dumping_yard

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MicrobeMatch AI | Bioremediation Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM UI DESIGN
# =====================================================

st.markdown("""
<style>

/* ---------- GLOBAL ---------- */

.stApp {
    background: #f4f8f5;
    color: #243b30;
}

[data-testid="stHeader"] {
    background: rgba(244, 248, 245, 0.95);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

html, body, [class*="css"] {
    font-family: 'Segoe UI', sans-serif;
}

h1 {
    color: #164b35 !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2 {
    color: #205d40 !important;
    font-weight: 750 !important;
}

h3 {
    color: #286b49 !important;
    font-weight: 700 !important;
}

p, label, .stMarkdown {
    color: #40594b;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #103d2c 0%,
        #174f38 55%,
        #216344 100%
    );
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #d5e9dc !important;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.2);
}

[data-testid="stSidebar"] label {
    color: #e7f4eb !important;
    font-weight: 600;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,0.06);
    border-radius: 10px;
    padding: 10px 12px;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(255,255,255,0.16);
}

/* ---------- HERO SECTION ---------- */

.hero {
    background: linear-gradient(
        120deg,
        #103d2c,
        #176443,
        #25865b
    );
    padding: 48px 45px;
    border-radius: 22px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 12px 30px rgba(22, 89, 58, 0.16);
}

.hero-label {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    padding: 7px 14px;
    border-radius: 30px;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
    color: #d8f5e2;
    margin-bottom: 18px;
}

.hero h1 {
    color: white !important;
    font-size: 44px;
    margin-bottom: 12px;
}

.hero p {
    color: #e0f1e5 !important;
    font-size: 16px;
    line-height: 1.8;
    max-width: 750px;
}

.hero-bottom {
    margin-top: 22px;
    color: #c4e8d0;
    font-size: 13px;
    letter-spacing: 0.5px;
}

/* ---------- SECTION HEADERS ---------- */

.section-label {
    color: #268151;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.section-description {
    color: #718579;
    font-size: 14px;
    margin-bottom: 22px;
}

/* ---------- STATISTIC CARDS ---------- */

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e2ece4;
    border-radius: 15px;
    padding: 19px 20px;
    box-shadow: 0 4px 14px rgba(23, 74, 48, 0.045);
}

[data-testid="stMetricLabel"] {
    color: #718579 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #176443 !important;
    font-weight: 800 !important;
}

/* ---------- CONTENT CARDS ---------- */

.feature-card {
    background: white;
    border: 1px solid #e1ebe3;
    border-radius: 16px;
    padding: 23px;
    height: 100%;
    min-height: 150px;
    box-shadow: 0 4px 14px rgba(23, 74, 48, 0.04);
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

.feature-card h3 {
    font-size: 17px;
    margin-bottom: 8px;
}

.feature-card p {
    font-size: 13px;
    line-height: 1.7;
    color: #718579;
}

/* ---------- BUTTONS ---------- */

.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background: linear-gradient(120deg, #176443, #25875a);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 700;
    min-height: 43px;
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background: #104b32;
    color: white !important;
    border: none;
    box-shadow: 0 5px 14px rgba(23,100,67,0.2);
    transform: translateY(-1px);
}

/* ---------- INPUTS ---------- */

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background: #ffffff !important;
    color: #244b36 !important;
    border-radius: 9px !important;
}

.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stSlider label {
    color: #315c43 !important;
    font-weight: 650 !important;
}

/* ---------- FORMS ---------- */

[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #e1ebe3;
    border-radius: 17px;
    padding: 25px;
    box-shadow: 0 5px 18px rgba(23, 74, 48, 0.04);
}

/* ---------- DATA TABLES ---------- */

[data-testid="stDataFrame"] {
    border: 1px solid #e1ebe3;
    border-radius: 12px;
    overflow: hidden;
}

/* ---------- EXPANDERS ---------- */

[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #e0ebe2;
    border-radius: 12px;
    margin-bottom: 10px;
}

/* ---------- MESSAGES ---------- */

.stAlert {
    border-radius: 11px;
}

/* ---------- DIVIDERS ---------- */

hr {
    border-color: #dce9df;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* ---------- FOOTER ---------- */

.footer {
    text-align: center;
    color: #829589;
    font-size: 12px;
    padding: 20px 0 5px;
    letter-spacing: 0.4px;
}

/* ---------- SMALL SCREEN ---------- */

@media (max-width: 768px) {
    .hero {
        padding: 28px 22px;
    }

    .hero h1 {
        font-size: 32px;
    }

    .block-container {
        padding-top: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# REUSABLE UI HELPERS
# =====================================================

def page_header(title, description, icon="🌱"):
    st.markdown(
        f"""
        <div class="section-label">MICROBEMATCH AI / RESEARCH PLATFORM</div>
        <h1>{icon} {title}</h1>
        <div class="section-description">{description}</div>
        """,
        unsafe_allow_html=True
    )


def section_title(title, description=None):
    st.markdown(f"### {title}")

    if description:
        st.caption(description)


def display_result_metrics(result):
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Pollutant Records",
        len(result["pollutant"])
    )

    col2.metric(
        "Associated Genes",
        len(result["genes"])
    )

    col3.metric(
        "Degradation Pathways",
        len(result["pathways"])
    )


def display_research_tables(result):

    section_title("Pollutant Research Records")
    st.dataframe(
        result["pollutant"],
        use_container_width=True,
        hide_index=True
    )

    section_title("Associated Genes")
    if result["genes"].empty:
        st.info("No associated gene records found.")
    else:
        st.dataframe(
            result["genes"],
            use_container_width=True,
            hide_index=True
        )

    section_title("Degradation Pathways")
    if result["pathways"].empty:
        st.info("No associated pathway records found.")
    else:
        st.dataframe(
            result["pathways"],
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown(
        """
        <div style="padding:12px 0 22px;">
            <div style="font-size:38px;">🌱</div>
            <div style="font-size:23px;font-weight:800;">
                MicrobeMatch AI
            </div>
            <div style="font-size:11px;letter-spacing:1px;
                        color:#b8ddc6;">
                ENVIRONMENTAL INTELLIGENCE
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### PLATFORM MENU")

    page = st.radio(
        "Navigate",
        [
            "Home",
            "Contamination Analysis",
            "Dumping Yard Assessment",
            "AI Recommendations",
            "Microbial Consortium Recommendations",
            "Degradation Pathways",
            "Sustainability Dashboard",
            "Research Report"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        """
        <div style="font-size:12px;color:#d5e9dc;
                    line-height:1.8;">
            <b>ABOUT THE PLATFORM</b><br>
            A research-based platform exploring
            microbial bioremediation through
            scientific databases.
            <br><br>
            <span style="color:#a9d6b8;">
                🌍 Sustainable research<br>
                🧬 Microbial intelligence<br>
                🔬 Scientific evidence
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.markdown(
        """
        <div class="hero">
            <div class="hero-label">
                ENVIRONMENTAL TECHNOLOGY PLATFORM
            </div>
            <h1>MicrobeMatch AI 🌱</h1>
            <p>
                An AI-assisted environmental bioremediation
                platform connecting scientific research,
                microbial data and environmental analysis
                to explore biological approaches to pollution.
            </p>
            <div class="hero-bottom">
                SCIENCE &nbsp; • &nbsp; MICROBES &nbsp; • &nbsp;
                SUSTAINABILITY
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-label">PLATFORM OVERVIEW</div>',
        unsafe_allow_html=True
    )

    st.header("Turning Research Into Environmental Insights")

    st.write(
        "MicrobeMatch AI is designed to explore pollutant "
        "degradation data and identify potential microbial "
        "bioremediation candidates using scientific databases."
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    col1.metric("Research Databases", "04")
    col2.metric("Total Database Records", "13,231")
    col3.metric("Research Focus", "Bioremediation")

    st.divider()

    st.markdown(
        '<div class="section-label">EXPLORE THE PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.header("Research & Analysis Modules")

    cards = [
        (
            "🔬",
            "Contamination Analysis",
            "Explore pollutant records and environmental site conditions."
        ),
        (
            "🧬",
            "AI Recommendations",
            "Explore pollutant-associated genes and biological pathways."
        ),
        (
            "🦠",
            "Microbial Consortia",
            "Investigate experimentally documented microbial combinations."
        ),
        (
            "⚗️",
            "Degradation Pathways",
            "Explore biological pathways associated with pollutants."
        ),
        (
            "🌍",
            "Sustainability Dashboard",
            "View the scientific databases powering the platform."
        ),
        (
            "📄",
            "Research Reports",
            "Generate and download pollutant research summaries."
        )
    ]

    for start in range(0, len(cards), 3):

        cols = st.columns(3)

        for col, card in zip(cols, cards[start:start + 3]):

            with col:

                st.markdown(
                    f"""
                    <div class="feature-card">
                        <div class="feature-icon">{card[0]}</div>
                        <h3>{card[1]}</h3>
                        <p>{card[2]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()

    st.info(
        "MicrobeMatch AI presents research-based database "
        "associations. Experimental validation is necessary "
        "before applying findings to real-world sites."
    )


# =====================================================
# CONTAMINATION ANALYSIS
# =====================================================

elif page == "Contamination Analysis":

    page_header(
        "Contamination Analysis",
        "Analyse environmental conditions and explore pollutant-related scientific evidence.",
        "🌍"
    )

    with st.form("contamination_form"):

        st.markdown("### Environmental Site Information")

        col1, col2 = st.columns(2)

        with col1:

            pollutant = st.text_input(
                "Pollutant Name",
                placeholder="Example: Phenol"
            )

            category = st.selectbox(
                "Pollutant Category",
                [
                    "Organic",
                    "Industrial Chemical",
                    "Heavy Metal",
                    "Other"
                ]
            )

            site_type = st.selectbox(
                "Contaminated Site Type",
                [
                    "Soil",
                    "Water",
                    "Industrial Wastewater",
                    "Agricultural Land"
                ]
            )

        with col2:

            ph = st.number_input(
                "Environmental pH",
                min_value=0.0,
                max_value=14.0,
                value=7.0,
                step=0.1
            )

            moisture = st.slider(
                "Moisture Level (%)",
                0,
                100,
                50
            )

            contamination = st.selectbox(
                "Contamination Level",
                ["Low", "Moderate", "High"]
            )

        submitted = st.form_submit_button(
            "🔍 Analyse Contamination",
            use_container_width=True
        )

    if submitted:

        if not pollutant.strip():

            st.warning("Please enter a pollutant name.")

        else:

            with st.spinner("Searching scientific databases..."):

                result = find_microbes(pollutant.strip())

            st.session_state["pollutant"] = pollutant.strip()

            st.session_state["site_profile"] = {
                "Pollutant": pollutant.strip(),
                "Category": category,
                "Site Type": site_type,
                "pH": ph,
                "Moisture": moisture,
                "Contamination Level": contamination
            }

            st.session_state["analysis_result"] = result

    if "site_profile" in st.session_state:

        profile = st.session_state["site_profile"]
        result = st.session_state.get("analysis_result")

        st.divider()

        st.header("Environmental Site Profile")

        col1, col2, col3 = st.columns(3)

        col1.metric("Environmental pH", profile["pH"])
        col2.metric("Moisture", f'{profile["Moisture"]}%')
        col3.metric("Contamination", profile["Contamination Level"])

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Pollutant:**", profile["Pollutant"])
            st.write("**Category:**", profile["Category"])

        with col2:
            st.write("**Site Type:**", profile["Site Type"])

        st.divider()

        st.header("🌍 Environmental Site Assessment")

        # PH ASSESSMENT

        section_title("1. pH Assessment")

        ph = profile["pH"]

        if ph < 6.5:

            ph_status = "Acidic"

            ph_message = (
                "The recorded pH is below neutral. Acidity "
                "should be considered during further "
                "bioremediation investigation."
            )

        elif ph <= 7.5:

            ph_status = "Near Neutral"

            ph_message = (
                "The recorded pH is close to neutral. "
                "This is a useful baseline for further "
                "environmental investigation."
            )

        else:

            ph_status = "Alkaline"

            ph_message = (
                "The recorded pH is above neutral. "
                "Alkalinity should be considered during "
                "further bioremediation investigation."
            )

        st.metric("pH Classification", ph_status)
        st.info(ph_message)

        # MOISTURE ASSESSMENT

        section_title("2. Moisture Assessment")

        moisture = profile["Moisture"]

        if moisture < 30:

            moisture_status = "Low Moisture"

            moisture_message = (
                "The recorded moisture level is low. "
                "Water availability may need further investigation."
            )

        elif moisture <= 70:

            moisture_status = "Moderate Moisture"

            moisture_message = (
                "The recorded moisture level is moderate. "
                "Further assessment of site-specific conditions "
                "is recommended."
            )

        else:

            moisture_status = "High Moisture"

            moisture_message = (
                "The recorded moisture level is high. "
                "Drainage and oxygen availability may need "
                "further investigation."
            )

        st.metric("Moisture Classification", moisture_status)
        st.info(moisture_message)

        # CONTAMINATION ASSESSMENT

        section_title("3. Contamination Severity")

        contamination = profile["Contamination Level"]

        if contamination == "High":

            st.error(
                "High contamination reported. Detailed site "
                "investigation and remediation planning are recommended."
            )

        elif contamination == "Moderate":

            st.warning(
                "Moderate contamination reported. Further "
                "monitoring and site assessment are recommended."
            )

        else:

            st.success(
                "Low contamination reported. Continue environmental monitoring."
            )

        # SITE INSIGHTS

        section_title("4. Site-Specific Insights")

        site_messages = {

            "Soil": (
                "Soil remediation studies should consider soil "
                "composition, pH, moisture, aeration and pollutant concentration."
            ),

            "Water": (
                "Water remediation studies should consider water chemistry, "
                "dissolved oxygen, pH and pollutant concentration."
            ),

            "Industrial Wastewater": (
                "Wastewater treatment studies should consider chemical "
                "composition, pH, oxygen availability and treatment conditions."
            ),

            "Agricultural Land": (
                "Agricultural land assessment should consider soil quality, "
                "crop safety, moisture and possible effects on surrounding ecosystems."
            )
        }

        st.info(site_messages[profile["Site Type"]])

        st.divider()

        # DATABASE ANALYSIS

        st.header("🔬 Scientific Database Analysis")

        if result is None:

            st.warning(
                "No matching pollutant records were found "
                "in the available database."
            )

        else:

            display_result_metrics(result)

            display_research_tables(result)

            if (
                "pathname" in result["pathways"].columns
                and not result["pathways"].empty
            ):

                st.divider()

                section_title("Pathway Distribution")

                pathway_counts = (
                    result["pathways"]["pathname"]
                    .value_counts()
                    .head(10)
                    .reset_index()
                )

                pathway_counts.columns = ["Pathway", "Records"]

                fig = px.bar(
                    pathway_counts,
                    x="Pathway",
                    y="Records",
                    text="Records",
                    title="Top 10 Associated Degradation Pathways",
                    color="Records",
                    color_continuous_scale=["#b8e4c8", "#176443"]
                )

                fig.update_layout(
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    font_color="#315c43",
                    title_font_color="#164b35",
                    xaxis_title="Pathway",
                    yaxis_title="Number of Records"
                )

                st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "Environmental assessments are preliminary. Database matches "
            "do not establish microbial suitability or remediation effectiveness."
        )



# =====================================================
# DUMPING YARD ASSESSMENT
# =====================================================

elif page == "Dumping Yard Assessment":

    page_header(
        "Dumping Yard Assessment",
        "Compare reported site conditions with pollutant and published microbial-consortium research evidence.",
        "🏞️"
    )

    st.info(
        "Enter information from a site survey or laboratory report. "
        "This module retrieves research evidence and compares reported conditions; "
        "it does not prescribe a treatment or predict field performance."
    )

    with st.form("dumping_yard_assessment_form"):
        st.markdown("### Dumping Yard / Site Information")

        site_name = st.text_input(
            "Site or Dumping Yard Name (optional)",
            placeholder="Example: Site A"
        )

        pollutants_input = st.text_area(
            "Known Pollutant(s)",
            placeholder="Example: Phenol\nSeparate multiple pollutants with commas."
        )

        microorganisms_input = st.text_area(
            "Microorganisms Already Identified (optional)",
            placeholder="Enter only organisms confirmed by laboratory testing or a reliable report."
        )

        col1, col2 = st.columns(2)

        with col1:
            site_ph = st.number_input(
                "Soil / Site pH",
                min_value=0.0,
                max_value=14.0,
                value=7.0,
                step=0.1
            )

            site_temperature = st.number_input(
                "Site Temperature (°C)",
                min_value=-10.0,
                max_value=80.0,
                value=25.0,
                step=0.5
            )

        with col2:
            site_moisture = st.slider(
                "Moisture Level (%)",
                min_value=0,
                max_value=100,
                value=50
            )

            site_concentration = st.number_input(
                "Pollutant Concentration (mg/L)",
                min_value=0.0,
                value=100.0,
                step=10.0,
                help="Enter a value in mg/L only. Do not enter soil concentration in mg/kg here."
            )

        st.caption(
            "Concentration-unit note: the current consortium dataset reports concentration in mg/L. "
            "Do not compare a soil result in mg/kg with this field."
        )

        run_assessment = st.form_submit_button(
            "🔍 Assess Dumping Yard",
            use_container_width=True
        )

    if run_assessment:
        if not pollutants_input.strip():
            st.warning("Please enter at least one known pollutant.")
        else:
            with st.spinner("Comparing site inputs with available research databases..."):
                try:
                    assessment = assess_dumping_yard(
                        pollutants_input.strip(),
                        microorganisms_input.strip(),
                        site_ph,
                        site_temperature,
                        site_moisture,
                        site_concentration
                    )
                    st.session_state["dumping_yard_assessment"] = assessment
                    st.session_state["dumping_yard_site_name"] = site_name.strip()
                    st.session_state["dumping_yard_pollutants"] = pollutants_input.strip()
                    st.session_state["dumping_yard_microorganisms"] = microorganisms_input.strip()
                except Exception as exc:
                    st.error(f"The assessment could not be completed: {exc}")
                    st.info(
                        "Check that site_assessment.py is saved in the same folder as app.py "
                        "and that the required CSV files are inside the data folder."
                    )

    if "dumping_yard_assessment" in st.session_state:
        assessment = st.session_state["dumping_yard_assessment"]

        st.divider()
        st.header("Assessment Results")

        saved_site_name = st.session_state.get("dumping_yard_site_name", "")
        if saved_site_name:
            st.write(f"**Site:** {saved_site_name}")

        st.write(
            "**Pollutants assessed:**",
            st.session_state.get("dumping_yard_pollutants", "")
        )

        saved_microbes = st.session_state.get("dumping_yard_microorganisms", "")
        st.write(
            "**Previously identified microorganisms:**",
            saved_microbes if saved_microbes else "Not provided"
        )

        metric1, metric2, metric3 = st.columns(3)
        evidence_df = assessment.get("pollutant_evidence", pd.DataFrame())
        consortia_df = assessment.get("consortia", pd.DataFrame())

        metric1.metric(
            "Pollutant Evidence Rows",
            int(evidence_df["BioRemPP Records"].sum())
            if not evidence_df.empty and "BioRemPP Records" in evidence_df.columns
            else 0
        )
        metric2.metric("Published Consortium Records", len(consortia_df))
        metric3.metric(
            "HADEG / KEGG Records",
            f'{assessment.get("gene_database_rows", 0):,} / '
            f'{assessment.get("pathway_database_rows", 0):,}'
        )

        st.subheader("1. Pollutant Evidence")
        if evidence_df.empty:
            st.warning("No pollutant evidence rows were found for the entered pollutant(s).")
        else:
            st.dataframe(evidence_df, use_container_width=True, hide_index=True)

        st.subheader("2. Published Microbial Consortium Evidence")
        if consortia_df.empty:
            st.info(
                "No matching published consortium records were found in the current consortium dataset."
            )
        else:
            st.caption(
                "The comparison score is a simple rule-based similarity indicator based on "
                "the available study fields. It is not an AI-validated prediction of microbial "
                "compatibility, safety, or remediation success."
            )
            st.dataframe(
                consortia_df,
                use_container_width=True,
                hide_index=True
            )

            if "Comparison Score" in consortia_df.columns:
                st.subheader("3. Comparison Overview")
                score_view = consortia_df[
                    ["Consortium ID", "Pollutant", "Comparison Score", "Comparison Notes"]
                ].copy()
                st.dataframe(score_view, use_container_width=True, hide_index=True)

            st.download_button(
                "⬇️ Download Consortium Evidence (CSV)",
                data=consortia_df.to_csv(index=False).encode("utf-8"),
                file_name="MicrobeMatch_Dumping_Yard_Consortium_Evidence.csv",
                mime="text/csv",
                use_container_width=True
            )

        st.divider()
        st.warning(
            "Scientific limitation: database associations and published study results do not "
            "confirm that a consortium will work at this dumping yard. The current consortium "
            "dataset has limited pollutant coverage. Soil concentration units, bioavailability, "
            "site chemistry, toxicity, oxygen availability and local conditions require expert "
            "assessment and laboratory / pilot validation before any field application."
        )


# =====================================================
# AI RECOMMENDATIONS
# =====================================================

elif page == "AI Recommendations":

    page_header(
        "AI Recommendations",
        "Explore pollutant-associated genes, enzymes and degradation evidence.",
        "🧬"
    )

    pollutant = st.text_input(
        "Enter Pollutant Name",
        value=st.session_state.get("pollutant", ""),
        placeholder="Example: Phenol"
    )

    if st.button("🔍 Find Recommendations"):

        if not pollutant.strip():

            st.warning("Please enter a pollutant name.")

        else:

            with st.spinner("Analysing microbial research records..."):

                result = find_microbes(pollutant.strip())

            st.session_state["recommendation_result"] = result

    if "recommendation_result" in st.session_state:

        result = st.session_state["recommendation_result"]

        if result is None:

            st.error("No matching records found in the database.")

        else:

            st.success("Matching research records found!")

            display_result_metrics(result)

            display_research_tables(result)

            if "enzymes" in result:

                st.divider()

                section_title("Associated Enzyme Information")

                st.dataframe(
                    result["enzymes"],
                    use_container_width=True,
                    hide_index=True
                )

            st.info(
                "These are scientific database associations, "
                "not confirmed microbial recommendations."
            )


# =====================================================
# MICROBIAL CONSORTIUM RECOMMENDATIONS
# =====================================================

elif page == "Microbial Consortium Recommendations":

    page_header(
        "Microbial Consortium Recommendations",
        "Explore experimentally documented microbial consortia associated with pollutant degradation.",
        "🦠"
    )

    st.info(
        "This section retrieves consortium records from published research. "
        "It does not generate or experimentally validate new microbial combinations."
    )

    pollutant = st.text_input(
        "Enter Pollutant Name",
        value=st.session_state.get("pollutant", "Phenol"),
        placeholder="Example: Phenol",
        key="consortium_pollutant"
    )

    if st.button("🦠 Find Microbial Consortia"):

        if not pollutant.strip():

            st.warning("Please enter a pollutant name.")

        else:

            with st.spinner("Searching consortium database..."):

                consortia = find_consortia(pollutant.strip())

            st.session_state["consortia_result"] = consortia
            st.session_state["consortia_search"] = pollutant.strip()

    if "consortia_result" in st.session_state:

        consortia = st.session_state["consortia_result"]

        if consortia is None or consortia.empty:

            st.warning("No matching consortium records found.")

        else:

            st.success(f"Found {len(consortia)} research records.")

            col1, col2 = st.columns(2)

            col1.metric("Consortium Records", len(consortia))
            col2.metric(
                "Pollutant",
                st.session_state["consortia_search"]
            )

            st.divider()

            section_title("Available Microbial Consortia")

            for _, row in consortia.iterrows():

                with st.expander(f"🦠 {row['Consortium_ID']}"):

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write("**Pollutant:**", row["Pollutant"])

                        st.write(
                            "**Microorganisms:**",
                            row["Microorganisms"]
                        )

                        st.write("**Site Type:**", row["Site_Type"])

                        st.write(
                            "**Concentration:**",
                            "Not reported"
                            if pd.isna(row["Concentration_mg_L"])
                            else f"{row['Concentration_mg_L']} mg/L"
                        )

                        st.write(
                            "**Degradation Percentage:**",
                            "Not reported"
                            if pd.isna(row["Degradation_Percentage"])
                            else f"{row['Degradation_Percentage']}%"
                        )

                    with col2:

                        st.write(
                            "**Duration:**",
                            "Not reported"
                            if pd.isna(row["Duration_Hours"])
                            else f"{row['Duration_Hours']} hours"
                        )

                        st.write(
                            "**pH:**",
                            "Not reported"
                            if pd.isna(row["pH"])
                            else row["pH"]
                        )

                        st.write(
                            "**Temperature:**",
                            "Not reported"
                            if pd.isna(row["Temperature_C"])
                            else f"{row['Temperature_C']} °C"
                        )

                        st.write(
                            "**Pathway:**",
                            row["Pathway"]
                            if pd.notna(row["Pathway"])
                            else "Not reported"
                        )

                    st.divider()

                    st.write("**Evidence Type:**", row["Evidence_Type"])

                    st.write("**Research Reference:**", row["Reference"])

                    st.write(
                        "**DOI:**",
                        row["DOI"]
                        if pd.notna(row["DOI"])
                        else "Not available"
                    )

            st.divider()

            section_title("Research Database Table")

            st.dataframe(
                consortia,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Reported experimental results are specific to the conditions "
                "of each research study. They should not be interpreted as "
                "guaranteed performance at the user's contaminated site."
            )


# =====================================================
# DEGRADATION PATHWAYS
# =====================================================

elif page == "Degradation Pathways":

    page_header(
        "Degradation Pathways",
        "Explore biological pathways and their associations with pollutants.",
        "⚗️"
    )

    pollutant = st.text_input(
        "Enter Pollutant Name",
        value=st.session_state.get("pollutant", ""),
        placeholder="Example: Phenol"
    )

    if st.button("⚗️ Explore Pathways"):

        if not pollutant.strip():

            st.warning("Please enter a pollutant name.")

        else:

            with st.spinner("Retrieving pathway information..."):

                result = find_microbes(pollutant.strip())

            st.session_state["pathway_result"] = result

    if "pathway_result" in st.session_state:

        result = st.session_state["pathway_result"]

        if result is None:

            st.error("No matching records found.")

        elif result["pathways"].empty:

            st.info("No associated pathway records found.")

        else:

            st.success("Pathway records retrieved!")

            section_title("Associated Biological Pathways")

            st.dataframe(
                result["pathways"],
                use_container_width=True,
                hide_index=True
            )

            if "pathname" in result["pathways"].columns:

                pathway_counts = (
                    result["pathways"]["pathname"]
                    .value_counts()
                    .reset_index()
                )

                pathway_counts.columns = ["Pathway", "Records"]

                st.divider()

                section_title("Pathway Distribution")

                fig = px.bar(
                    pathway_counts,
                    x="Pathway",
                    y="Records",
                    text="Records",
                    color="Records",
                    color_continuous_scale=["#b8e4c8", "#176443"],
                    title="Distribution of Associated Pathways"
                )

                fig.update_layout(
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    font_color="#315c43",
                    title_font_color="#164b35"
                )

                st.plotly_chart(fig, use_container_width=True)


# =====================================================
# SUSTAINABILITY DASHBOARD
# =====================================================

elif page == "Sustainability Dashboard":

    page_header(
        "Sustainability Dashboard",
        "An overview of the scientific databases powering MicrobeMatch AI.",
        "🌍"
    )

    databases = {
        "BioRemPP": "biorempp_db.csv",
        "HADEG": "hadeg_db.csv",
        "KEGG": "kegg_degradation_db.csv",
        "ToxCSM": "toxcsm_db.csv"
    }

    database_results = {}

    for database_name, filename in databases.items():

        database_results[database_name] = load_database(filename)

    columns = st.columns(4)

    total_records = 0

    for index, (database_name, data) in enumerate(database_results.items()):

        with columns[index]:

            if data is not None:

                count = len(data)
                total_records += count

                st.metric(database_name, f"{count:,} records")

            else:

                st.metric(database_name, "Unavailable")

    st.divider()

    col1, col2 = st.columns(2)

    col1.metric("Total Available Records", f"{total_records:,}")
    col2.metric("Integrated Research Databases", "04")

    st.divider()

    section_title("About the Research Databases")

    database_descriptions = [
        (
            "BioRemPP",
            "🧬",
            "Bioremediation-related research information."
        ),
        (
            "HADEG",
            "⚗️",
            "Hydrocarbon degradation-associated genes."
        ),
        (
            "KEGG",
            "🔬",
            "Biological pathway information."
        ),
        (
            "ToxCSM",
            "🧪",
            "Chemical toxicity-related information."
        )
    ]

    for start in range(0, len(database_descriptions), 2):

        cols = st.columns(2)

        for col, item in zip(cols, database_descriptions[start:start + 2]):

            with col:

                st.markdown(
                    f"""
                    <div class="feature-card">
                        <div class="feature-icon">{item[1]}</div>
                        <h3>{item[0]}</h3>
                        <p>{item[2]}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()

    section_title("Additional Research Dataset")

    consortium_data = load_database("microbial_consortia.csv")

    if consortium_data is not None:

        st.metric(
            "Microbial Consortium Records",
            f"{len(consortium_data):,}"
        )

        st.caption(
            "Additional dataset containing published microbial consortium research."
        )

    else:

        st.info("Microbial consortium dataset is unavailable.")


# =====================================================
# RESEARCH REPORT
# =====================================================

elif page == "Research Report":

    page_header(
        "Research Report",
        "Generate and download a scientific research summary for a pollutant.",
        "📄"
    )

    pollutant = st.text_input(
        "Enter Pollutant Name",
        value=st.session_state.get("pollutant", ""),
        placeholder="Example: Phenol"
    )

    if st.button("📄 Generate Research Report"):

        if not pollutant.strip():

            st.warning("Please enter a pollutant name.")

        else:

            with st.spinner("Generating research summary..."):

                result = find_microbes(pollutant.strip())

                consortia = find_consortia(pollutant.strip())

            if result is None:

                st.error("No matching research records found.")

            else:

                consortium_text = (
                    consortia.to_string(index=False)
                    if consortia is not None and not consortia.empty
                    else "No matching consortium records found."
                )

                report = f"""
MICROBEMATCH AI
RESEARCH SUMMARY

Pollutant: {pollutant.strip()}

========================================
POLLUTANT RECORDS
========================================

{result['pollutant'].to_string(index=False)}

========================================
ASSOCIATED GENES
========================================

{result['genes'].to_string(index=False)}

========================================
DEGRADATION PATHWAYS
========================================

{result['pathways'].to_string(index=False)}

========================================
MICROBIAL CONSORTIUM RESEARCH
========================================

{consortium_text}

========================================
SCIENTIFIC DISCLAIMER
========================================

This report presents scientific database associations
and published consortium research records.

It does not establish real-world remediation
effectiveness or guarantee microbial performance.

Experimental validation is required.
"""

                st.session_state["generated_report"] = report
                st.session_state["report_pollutant"] = pollutant.strip()

    if "generated_report" in st.session_state:

        st.success(
            f"Research report generated for "
            f"{st.session_state['report_pollutant']}!"
        )

        with st.expander("Preview Research Report", expanded=True):

            st.text(st.session_state["generated_report"])

        st.download_button(
            label="⬇️ Download Research Report",
            data=st.session_state["generated_report"],
            file_name=(
                f"MicrobeMatch_{st.session_state['report_pollutant']}_Report.txt"
                .replace(" ", "_")
            ),
            mime="text/plain",
            use_container_width=True
        )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        🌱 <b>MICROBEMATCH AI</b><br>
        Research-Based Environmental Solutions<br>
        <span style="font-size:11px;">
            Connecting Microbial Research With Sustainability
        </span>
    </div>
    """,
    unsafe_allow_html=True
)
