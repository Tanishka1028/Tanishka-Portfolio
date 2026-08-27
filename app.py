import streamlit as st
import base64


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Tanishka Sharma | Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CLEAN VISUAL STYLING
# ============================================================

st.markdown(
    """
    <style>

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        visibility: hidden;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 3rem;
        padding-bottom: 4rem;
    }

    .small-text {
        font-size: 13px;
        letter-spacing: 2px;
        text-transform: uppercase;
        opacity: 0.55;
        font-weight: 700;
    }

    .big-name {
        font-size: 58px;
        font-weight: 800;
        line-height: 1.05;
    }

    .role-text {
        font-size: 24px;
        font-weight: 500;
        margin-top: 10px;
    }

    .description {
        font-size: 17px;
        line-height: 1.8;
        max-width: 850px;
        opacity: 0.8;
    }

    .availability {
        font-size: 14px;
        font-weight: 650;
        padding: 10px 16px;
        border: 1px solid rgba(128,128,128,0.3);
        border-radius: 25px;
        display: inline-block;
        margin-top: 18px;
    }

    .section-label {
        font-size: 12px;
        letter-spacing: 2px;
        font-weight: 700;
        opacity: 0.5;
        margin-top: 55px;
    }

    .section-title {
        font-size: 34px;
        font-weight: 780;
        margin-bottom: 5px;
    }

    .section-description {
        font-size: 15px;
        opacity: 0.65;
        margin-bottom: 25px;
    }

    .card {
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 18px;
        padding: 25px;
        min-height: 170px;
    }

    .card-title {
        font-size: 19px;
        font-weight: 750;
        margin-bottom: 10px;
    }

    .card-text {
        font-size: 14px;
        line-height: 1.65;
        opacity: 0.7;
    }

    .project-number {
        font-size: 11px;
        letter-spacing: 2px;
        font-weight: 700;
        opacity: 0.45;
    }

    .project-title {
        font-size: 22px;
        font-weight: 750;
        margin-top: 7px;
    }

    .project-tools {
        font-size: 13px;
        opacity: 0.55;
        margin-bottom: 15px;
    }

    .project-text {
        font-size: 15px;
        line-height: 1.7;
    }

    .quote {
        text-align: center;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 18px;
        padding: 30px;
        margin-top: 25px;
    }

    .quote-main {
        font-size: 23px;
        font-weight: 650;
        line-height: 1.5;
    }

    .quote-sub {
        font-size: 14px;
        opacity: 0.6;
        margin-top: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# RESUME
# ============================================================

def load_resume():

    try:

        with open("assets/resume.pdf", "rb") as file:
            return file.read()

    except FileNotFoundError:

        return None


resume_bytes = load_resume()


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("Tanishka Sharma")

    st.caption("Business Analytics Graduate")

    st.divider()

    st.subheader("Explore")

    page = st.radio(
        "Navigation",
        [
            "Home",
            "My Story",
            "Capabilities",
            "Experience",
            "Projects",
            "Finance Lab",
            "Beyond the Resume",
            "Education",
            "Resume",
            "Contact"
        ]
    )

    st.divider()

    st.subheader("Open to")

    st.write("📊 Business Analytics")
    st.write("🔎 Data Analytics")
    st.write("📈 Financial Analytics")
    st.write("💰 Finance — Entry Level")

    st.divider()

    st.caption("🟢 Available Immediately")
    st.caption("Open to Relocation")


# ============================================================
# HOME
# ============================================================

if page == "Home":

    # HERO
    st.markdown(
        '<p class="small-text">Business Analytics Graduate</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="big-name">Tanishka Sharma</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="role-text">Business Analytics · Data Analytics · Financial Analytics</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        """
        <div class="description">
        I am an early-career analyst who enjoys turning business
        questions, data and financial information into structured
        analysis and decision-ready insights.
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="availability">
        🟢 Open to Entry-Level Opportunities · Business Analytics ·
        Data Analytics · Financial Analytics · Finance
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")


    # BUTTONS
    col1, col2, col3 = st.columns(3)

    with col1:

        if resume_bytes:

            st.download_button(
                "📄 Download Resume",
                resume_bytes,
                "Tanishka_Sharma_Resume.pdf",
                "application/pdf",
                use_container_width=True
            )

        else:

            st.error(
                "Resume not found. Put resume.pdf inside assets."
            )


    with col2:

        st.link_button(
            "💼 LinkedIn",
            "https://www.linkedin.com/in/tanishka-sharma-a434982b8",
            use_container_width=True
        )


    with col3:

        st.link_button(
            "💻 GitHub",
            "https://github.com/Tanishka1028/ds_TanishkaSharma",
            use_container_width=True
        )


    # PROOF OF WORK
    st.markdown(
        '<div class="section-label">01 · Proof of Work</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">A Few Numbers</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">A snapshot of the scale of work and academic performance behind the portfolio.</div>',
        unsafe_allow_html=True
    )


    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:

        st.metric(
            "University CGPA",
            "9.04/10"
        )

    with c2:

        st.metric(
            "Records Automated",
            "50K+"
        )

    with c3:

        st.metric(
            "BI Dashboards",
            "3"
        )

    with c4:

        st.metric(
            "Stocks Analysed",
            "15+"
        )

    with c5:

        st.metric(
            "Customer Cohorts",
            "5"
        )


    # CAREER DIRECTION
    st.markdown(
        '<div class="section-label">02 · Career Direction</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Where I Want to Start</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">I am looking for an entry-level opportunity where I can learn from experienced teams while contributing with analytical, technical and business skills.</div>',
        unsafe_allow_html=True
    )


    role1, role2, role3, role4 = st.columns(4)


    with role1:

        with st.container(border=True):

            st.subheader("📊 Business Analytics")

            st.write(
                "Business questions, KPIs, reporting, dashboards "
                "and actionable insights."
            )


    with role2:

        with st.container(border=True):

            st.subheader("🔎 Data Analytics")

            st.write(
                "SQL, Python, statistics, exploratory analysis "
                "and data visualisation."
            )


    with role3:

        with st.container(border=True):

            st.subheader("📈 Financial Analytics")

            st.write(
                "Financial data, performance analysis, modelling "
                "and valuation."
            )


    with role4:

        with st.container(border=True):

            st.subheader("💰 Finance — Entry Level")

            st.write(
                "Financial analysis, modelling, valuation and "
                "investment research."
            )


    # ANALYST MINDSET
    st.markdown(
        '<div class="section-label">03 · Analyst Mindset</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">How I Approach Problems</div>',
        unsafe_allow_html=True
    )


    m1, m2, m3 = st.columns(3)


    with m1:

        with st.container(border=True):

            st.subheader("Start With the Question")

            st.write(
                "I prefer to understand the business question "
                "and the decision behind an analysis before "
                "deciding what data or method to use."
            )


    with m2:

        with st.container(border=True):

            st.subheader("Look for the Driver")

            st.write(
                "I am interested in going beyond reporting a "
                "number and investigating the patterns, "
                "relationships and possible reasons behind it."
            )


    with m3:

        with st.container(border=True):

            st.subheader("Communicate Clearly")

            st.write(
                "An analysis is most useful when the person "
                "making the decision can understand what the "
                "finding means and what deserves attention."
            )


# ============================================================
# MY STORY
# ============================================================

elif page == "My Story":

    st.markdown(
        '<div class="section-label">04 · My Story</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">More Than a One-Page Resume</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">The context behind my academic, technical and professional journey.</div>',
        unsafe_allow_html=True
    )


    st.write(
        """
        I recently completed my BBA in Business Analytics at
        Chandigarh University. My academic journey has given me
        exposure to Python, SQL, machine learning, business analytics,
        NLP, data visualisation and financial management.
        """
    )


    st.write(
        """
        What interests me most is the connection between a business
        problem and the information available to solve it. I enjoy
        understanding the question, working through the data and
        turning the analysis into something that can support a decision.
        """
    )


    st.write(
        """
        My internship at Craving Digital gave me practical exposure
        to this process. I worked with marketing and sales stakeholders,
        helped structure KPIs, automated data preparation and built
        Power BI dashboards.
        """
    )


    st.write(
        """
        My project work has allowed me to explore different sides
        of analytics — from customer and retail analysis to equity
        research, financial valuation, machine learning and
        Generative AI.
        """
    )


    st.markdown(
        """
        <div class="quote">

            <div class="quote-main">
            I want to understand not only what the data says,
            but why it matters.
            </div>

            <div class="quote-sub">
            The analytical mindset I am continuing to develop.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CAPABILITIES
# ============================================================

elif page == "Capabilities":

    st.markdown(
        '<div class="section-label">05 · Capabilities</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">My Analyst Toolkit</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">Technical skills supported by business and financial understanding.</div>',
        unsafe_allow_html=True
    )


    st.subheader("Data Analytics")

    data_skills = [
        "SQL",
        "Python",
        "Pandas",
        "NumPy",
        "Excel",
        "Statistics",
        "Hypothesis Testing",
        "EDA"
    ]

    st.write(" · ".join(data_skills))


    st.subheader("Business Intelligence")

    bi_skills = [
        "Power BI",
        "DAX",
        "Power Query",
        "Plotly",
        "Streamlit",
        "Dashboard Development"
    ]

    st.write(" · ".join(bi_skills))


    st.subheader("Financial Analytics")

    finance_skills = [
        "Financial Modelling",
        "DCF Valuation",
        "Comparable Companies",
        "Ratio Analysis",
        "Budgeting",
        "Forecasting",
        "FP&A Concepts"
    ]

    st.write(" · ".join(finance_skills))


    st.subheader("Machine Learning & AI")

    ai_skills = [
        "Scikit-learn",
        "Supervised Learning",
        "Unsupervised Learning",
        "LangChain",
        "Gemini API",
        "FAISS"
    ]

    st.write(" · ".join(ai_skills))


    st.subheader("Business Analysis")

    business_skills = [
        "Requirements Gathering",
        "Stakeholder Management",
        "KPI Design",
        "Root-Cause Analysis",
        "Cross-Functional Reporting"
    ]

    st.write(" · ".join(business_skills))


# ============================================================
# EXPERIENCE
# ============================================================

elif page == "Experience":

    st.markdown(
        '<div class="section-label">06 · Experience</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Business Analyst Internship</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">Practical exposure to analytics in a live business environment.</div>',
        unsafe_allow_html=True
    )


    with st.container(border=True):

        st.subheader("Business Analyst Intern")

        st.write("Craving Digital")

        st.caption("June 2025 – July 2025")


    st.write("")


    c1, c2, c3, c4 = st.columns(4)


    with c1:

        st.metric(
            "Records",
            "50K+"
        )


    with c2:

        st.metric(
            "Dashboards",
            "3"
        )


    with c3:

        st.metric(
            "Customer Cohorts",
            "5"
        )


    with c4:

        st.metric(
            "Core KPIs",
            "3"
        )


    st.subheader("What I Worked On")


    points = [
        "Collaborated with marketing and sales stakeholders to gather requirements and design a KPI framework.",
        "Worked with CAC, retention rate and conversion rate for weekly business reviews.",
        "Automated cleaning and querying of 50K+ records of multi-source campaign data using SQL and Python.",
        "Designed and deployed 3 interactive Power BI dashboards covering customer behaviour, sales performance and marketing ROI.",
        "Performed a 5-cohort customer segmentation analysis to identify high-value groups."
    ]


    for point in points:

        st.write("• " + point)


# ============================================================
# PROJECTS
# ============================================================

elif page == "Projects":

    st.markdown(
        '<div class="section-label">07 · Selected Work</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Projects</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">Work across analytics, finance, machine learning and Generative AI.</div>',
        unsafe_allow_html=True
    )


    # PROJECT 1

    with st.container(border=True):

        st.caption("PROJECT 01")

        st.subheader(
            "Retail Sales & Customer Insights Dashboard"
        )

        st.caption(
            "Power BI · DAX · Power Query · SQL"
        )

        st.write(
            """
            Built an interactive Power BI dashboard using a
            star-schema data model to analyse sales, profitability,
            customer retention and regional performance.
            """
        )

        st.write(
            """
            Developed DAX measures including YoY Growth,
            Profit Margin % and Retention Rate and performed
            root-cause analysis to identify underperforming regions.
            """
        )


    # PROJECT 2

    with st.container(border=True):

        st.caption("PROJECT 02")

        st.subheader(
            "Equity Research & Analytics Platform"
        )

        st.caption(
            "Python · Streamlit · yFinance"
        )

        c1, c2, c3 = st.columns(3)


        with c1:

            st.metric(
                "Stocks",
                "15+"
            )


        with c2:

            st.metric(
                "Valuation",
                "DCF + Comps"
            )


        with c3:

            st.metric(
                "Technical",
                "RSI + MA"
            )


        st.write(
            """
            Built a financial analytics platform integrating
            market data via yFinance for financial, technical
            and comparative analysis across 15+ stocks.
            """
        )


        st.write(
            """
            Applied RSI and Moving Average indicators for trend
            detection and implemented DCF and comparable-company
            valuation modules.
            """
        )


    # PROJECT 3

    with st.container(border=True):

        st.caption("PROJECT 03")

        st.subheader(
            "Robo-Advisor Project"
        )

        st.caption(
            "Python · Machine Learning · Streamlit"
        )


        c1, c2 = st.columns(2)


        with c1:

            st.metric(
                "Categories",
                "6"
            )


        with c2:

            st.metric(
                "Risk Tiers",
                "3"
            )


        st.write(
            """
            Developed an AI-powered advisory tool that assesses
            user risk profiles using machine-learning-based scoring
            and recommends personalised strategies across six
            categories and three tiers.
            """
        )


        st.write(
            """
            Modelled growth projections and automated the generation
            of downloadable client-ready reports.
            """
        )


    # PROJECT 4

    with st.container(border=True):

        st.caption("PROJECT 04")

        st.subheader(
            "AI Market Intelligence System"
        )

        st.caption(
            "Python · LangChain · FAISS · Gemini API · Streamlit"
        )

        st.write(
            """
            Engineered a Generative AI research assistant integrating
            Google Gemini with FAISS semantic search to answer
            business queries from live web and news data.
            """
        )


        st.write(
            """
            Designed for market and competitive intelligence using
            unstructured news and web information.
            """
        )


# ============================================================
# FINANCE LAB
# ============================================================

elif page == "Finance Lab":

    st.markdown(
        '<div class="section-label">08 · Finance</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Finance Lab</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">My growing focus on financial analytics, modelling, valuation and investment research.</div>',
        unsafe_allow_html=True
    )


    col1, col2 = st.columns(2)


    with col1:

        with st.container(border=True):

            st.subheader("Financial Analytics")

            st.write("✓ Financial Statement Analysis")
            st.write("✓ Revenue Forecasting")
            st.write("✓ Budgeting")
            st.write("✓ Working Capital Analysis")
            st.write("✓ Cash Flow Analysis")
            st.write("✓ FP&A Concepts")


    with col2:

        with st.container(border=True):

            st.subheader("Valuation & Research")

            st.write("✓ DCF Valuation")
            st.write("✓ Comparable Companies")
            st.write("✓ Ratio Analysis")
            st.write("✓ Peer Comparison")
            st.write("✓ Technical Analysis")
            st.write("✓ RSI")
            st.write("✓ Moving Averages")


    st.divider()


    st.subheader("My Financial Analysis Workflow")


    c1, c2, c3, c4 = st.columns(4)


    with c1:

        st.metric("01", "Understand")

        st.caption(
            "Understand the business and question."
        )


    with c2:

        st.metric("02", "Analyse")

        st.caption(
            "Study financial and operational information."
        )


    with c3:

        st.metric("03", "Value")

        st.caption(
            "Apply relevant analytical frameworks."
        )


    with c4:

        st.metric("04", "Communicate")

        st.caption(
            "Turn findings into a clear conclusion."
        )


    st.divider()


    st.subheader("Equity Research Platform")


    st.write(
        """
        My equity research project combines financial analysis,
        technical indicators and valuation across 15+ stocks.
        """
    )


    st.info(
        "DCF · Comparable Companies · RSI · Moving Averages"
    )


# ============================================================
# BEYOND THE RESUME
# ============================================================

elif page == "Beyond the Resume":

    st.markdown(
        '<div class="section-label">09 · Beyond the Resume</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">What You Won\'t Find on Page One</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">The interests and working principles that are harder to capture in a resume.</div>',
        unsafe_allow_html=True
    )


    col1, col2 = st.columns(2)


    with col1:

        with st.container(border=True):

            st.subheader("I Like the Why")

            st.write(
                """
                A dashboard can tell you that a number changed.
                I am interested in understanding what may have
                driven that change and what deserves attention next.
                """
            )


        with st.container(border=True):

            st.subheader("I Learn by Building")

            st.write(
                """
                I enjoy taking concepts from coursework and turning
                them into practical projects that can be tested,
                explored and improved.
                """
            )


    with col2:

        with st.container(border=True):

            st.subheader("Data + Finance Interests Me")

            st.write(
                """
                I am particularly interested in the intersection
                between quantitative analysis, financial information
                and business judgement.
                """
            )


        with st.container(border=True):

            st.subheader("I Am Early in the Journey")

            st.write(
                """
                I am a fresher building on a strong academic
                foundation and practical project experience. I am
                looking for an environment where I can contribute
                while continuing to learn.
                """
            )


    st.markdown(
        """
        <div class="quote">

            <div class="quote-main">
            Curious enough to ask better questions.
            Analytical enough to investigate them.
            Practical enough to communicate the answer.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# EDUCATION
# ============================================================

elif page == "Education":

    st.markdown(
        '<div class="section-label">10 · Education</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Education</div>',
        unsafe_allow_html=True
    )


    with st.container(border=True):

        st.subheader("Chandigarh University")

        st.write("BBA — Business Analytics")

        st.caption("August 2023 – June 2026")

        st.metric(
            "CGPA",
            "9.04 / 10"
        )

        st.subheader("Relevant Coursework")

        st.write(
            "Python · SQL · Machine Learning · Business Analytics · "
            "NLP · Data Visualisation · Financial Management"
        )


    st.markdown(
        '<div class="section-label">11 · Certification</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Continuing Finance Education</div>',
        unsafe_allow_html=True
    )


    with st.container(border=True):

        st.subheader(
            "CFI — Financial Modelling & Valuation Analyst"
        )

        st.write("FMVA — In Progress")

        st.caption("Expected 2026")


    st.markdown(
        '<div class="section-label">12 · Academic Performance</div>',
        unsafe_allow_html=True
    )


    c1, c2 = st.columns(2)


    with c1:

        st.metric(
            "Class XII",
            "95.2%"
        )

        st.caption(
            "St. Anne's Convent School · 2023"
        )


    with c2:

        st.metric(
            "Class X",
            "95.4%"
        )

        st.caption(
            "Gurukul World School · 2021"
        )


# ============================================================
# RESUME
# ============================================================

elif page == "Resume":

    st.markdown(
        '<div class="section-label">13 · Resume</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">My Resume</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">View or download my one-page resume.</div>',
        unsafe_allow_html=True
    )


    if resume_bytes:

        st.download_button(
            "📄 Download Resume",
            resume_bytes,
            "Tanishka_Sharma_Resume.pdf",
            "application/pdf",
            use_container_width=True
        )


        st.write("")


        st.subheader("Resume Preview")


        encoded_pdf = base64.b64encode(
            resume_bytes
        ).decode("utf-8")


        pdf_html = f"""
        <iframe
            src="data:application/pdf;base64,{encoded_pdf}"
            width="100%"
            height="900"
            style="border: 1px solid rgba(128,128,128,0.25);
                   border-radius: 12px;">
        </iframe>
        """


        st.markdown(
            pdf_html,
            unsafe_allow_html=True
        )


    else:

        st.error(
            "Resume not found. Make sure the file is assets/resume.pdf."
        )


# ============================================================
# CONTACT
# ============================================================

elif page == "Contact":

    st.markdown(
        '<div class="section-label">14 · Contact</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Let\'s Connect</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-description">I am actively looking for my first full-time opportunity in analytics or finance.</div>',
        unsafe_allow_html=True
    )


    st.markdown(
        """
        <div class="quote">

            <div class="quote-main">
            Looking for the opportunity to turn analytical
            potential into real business impact.
            </div>

            <div class="quote-sub">
            Open to entry-level opportunities in Business Analytics,
            Data Analytics, Financial Analytics and Finance.
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


    st.write("")


    col1, col2, col3 = st.columns(3)


    with col1:

        st.link_button(
            "💼 LinkedIn",
            "https://www.linkedin.com/in/tanishka-sharma-a434982b8",
            use_container_width=True
        )


    with col2:

        st.link_button(
            "💻 GitHub",
            "https://github.com/Tanishka1028/ds_TanishkaSharma",
            use_container_width=True
        )


    with col3:

        st.write("📧 tanishka1028@gmail.com")


    st.write("")

    st.success(
        "🟢 Available Immediately · Open to Relocation"
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Tanishka Sharma · Business Analytics · Data Analytics · "
    "Financial Analytics · Finance"
)