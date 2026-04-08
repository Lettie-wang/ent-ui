from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any

import streamlit as st


st.set_page_config(
    page_title="Supervisor Matching Prototype",
    page_icon=":mortar_board:",
    layout="wide",
    initial_sidebar_state="expanded",
)


@dataclass
class Supervisor:
    id: str
    name: str
    title: str
    university: str
    location: str
    research_areas: list[str]
    match_score: int
    availability: str
    funding: str
    methods: list[str]
    highlights: list[str]
    bio: str
    recent_topics: list[str]
    email: str
    personal_site: str


MOCK_SUPERVISORS: list[Supervisor] = [
    Supervisor(
        id="sup-001",
        name="Prof. Amelia Carter",
        title="Professor of Human-Centered AI",
        university="Northbridge University",
        location="London, UK",
        research_areas=["Human-AI Interaction", "Responsible AI", "EdTech"],
        match_score=94,
        availability="Open to PhD applicants for 2027 intake",
        funding="Department scholarship + external grants",
        methods=["Mixed methods", "User study", "LLM evaluation"],
        highlights=[
            "Strong alignment with your interest in interactive AI systems",
            "Currently supervising two projects on education-oriented LLM tools",
            "Publishes regularly in CHI and CSCW",
        ],
        bio=(
            "Focuses on how AI systems can support learning, decision-making, "
            "and collaboration while remaining interpretable and user-centered."
        ),
        recent_topics=[
            "Trust calibration in AI copilots",
            "Teacher-facing GenAI support tools",
            "Evaluation frameworks for educational agents",
        ],
        email="amelia.carter@northbridge.edu",
        personal_site="https://northbridge.edu/amelia-carter",
    ),
    Supervisor(
        id="sup-002",
        name="Dr. Daniel Kim",
        title="Associate Professor of Information Systems",
        university="Western Metro University",
        location="Melbourne, Australia",
        research_areas=["Information Systems", "Digital Innovation", "Platform Strategy"],
        match_score=88,
        availability="Likely available, pending grant confirmation",
        funding="Industry collaboration funding under review",
        methods=["Case study", "Qualitative interview", "Survey"],
        highlights=[
            "Good fit for product and platform-oriented research questions",
            "Works on real-world enterprise adoption of AI tools",
            "Offers strong industry partnership exposure",
        ],
        bio=(
            "Studies how organizations adopt intelligent systems and how product "
            "teams translate emerging AI capabilities into enterprise value."
        ),
        recent_topics=[
            "Enterprise GenAI adoption patterns",
            "Governance models for AI product teams",
            "Platform capabilities for knowledge work",
        ],
        email="daniel.kim@wmu.edu.au",
        personal_site="https://wmu.edu.au/faculty/daniel-kim",
    ),
    Supervisor(
        id="sup-003",
        name="Prof. Sofia Martinez",
        title="Professor of Learning Sciences",
        university="Pacific State Institute",
        location="California, USA",
        research_areas=["Learning Analytics", "AI in Education", "Student Experience"],
        match_score=83,
        availability="Open to discussing co-supervision",
        funding="Partial RA support available",
        methods=["Learning analytics", "Experiment", "Design-based research"],
        highlights=[
            "Relevant if you want a stronger education research angle",
            "Has experience translating prototypes into longitudinal pilots",
            "Potential fit for AI-assisted supervision support topics",
        ],
        bio=(
            "Explores how data-informed educational systems can improve student "
            "support, feedback loops, and equitable learning outcomes."
        ),
        recent_topics=[
            "AI-assisted formative feedback",
            "Student dashboard adoption",
            "Ethics in learning analytics pipelines",
        ],
        email="smartinez@psi.edu",
        personal_site="https://psi.edu/people/sofia-martinez",
    ),
]


def initialize_state() -> None:
    defaults: dict[str, Any] = {
        "page": "input",
        "profile_submitted": False,
        "student_profile": {},
        "match_results": [],
        "selected_supervisor_id": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_supervisor_by_id(supervisor_id: str | None) -> Supervisor | None:
    if not supervisor_id:
        return None
    return next((sup for sup in MOCK_SUPERVISORS if sup.id == supervisor_id), None)


def call_matching_backend(profile: dict[str, Any]) -> list[Supervisor]:
    """
    Placeholder for the real backend integration.

    Replace this function with an API call or direct module call once the
    matching service is ready. The current version returns filtered mock data.
    """
    interests = set(profile.get("research_interests", []))
    degree_goal = profile.get("degree_goal", "")

    ranked = []
    for supervisor in MOCK_SUPERVISORS:
        score_boost = len(interests.intersection(supervisor.research_areas)) * 3
        degree_boost = 2 if degree_goal == "PhD" and "Professor" in supervisor.title else 0
        final_score = min(supervisor.match_score + score_boost + degree_boost, 99)
        ranked.append((final_score, replace(supervisor, match_score=final_score)))

    ranked.sort(key=lambda item: item[0], reverse=True)
    return [supervisor for _, supervisor in ranked]


def go_to(page: str, supervisor_id: str | None = None) -> None:
    st.session_state.page = page
    if supervisor_id is not None:
        st.session_state.selected_supervisor_id = supervisor_id
    st.rerun()


def render_header() -> None:
    st.title("Supervisor Matching Prototype")
    st.caption(
        "Mock-data Streamlit prototype for validating user flow and product structure. "
        "The next step is backend matching integration."
    )


def render_sidebar() -> None:
    with st.sidebar:
        st.subheader("Prototype Scope")
        st.write("Current version:")
        st.write("- User input page")
        st.write("- Matching results page")
        st.write("- Supervisor detail page")
        st.write("- Session-based page navigation")

        st.write("Next version:")
        st.write("- Connect backend matching module")
        st.write("- Replace mock results with live ranking")
        st.write("- Support profile persistence / export")

        st.divider()
        st.subheader("Progress")
        status_text = "Submitted" if st.session_state.profile_submitted else "Not submitted"
        st.metric("Profile", status_text)
        st.metric("Results", len(st.session_state.match_results))

        if st.button("Reset Prototype", use_container_width=True):
            for key in [
                "page",
                "profile_submitted",
                "student_profile",
                "match_results",
                "selected_supervisor_id",
            ]:
                st.session_state.pop(key, None)
            initialize_state()
            st.rerun()


def render_input_page() -> None:
    st.markdown("## 1. User Input")
    st.write("This page collects applicant information and research preferences for matching.")

    with st.form("student_profile_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        with col1:
            full_name = st.text_input("Full name", placeholder="e.g. Alex Chen")
            degree_goal = st.selectbox("Target degree", ["PhD", "MPhil", "Master by Research"])
            preferred_region = st.multiselect(
                "Preferred regions",
                ["UK", "Europe", "USA", "Australia", "Asia"],
            )
            academic_background = st.text_area(
                "Academic background",
                placeholder="Summarize your major, methods training, and prior projects.",
                height=120,
            )
        with col2:
            research_interests = st.multiselect(
                "Research interests",
                [
                    "Human-AI Interaction",
                    "Responsible AI",
                    "EdTech",
                    "Information Systems",
                    "Digital Innovation",
                    "Platform Strategy",
                    "Learning Analytics",
                    "AI in Education",
                    "Student Experience",
                ],
            )
            methods = st.multiselect(
                "Preferred methods",
                [
                    "Qualitative interview",
                    "Survey",
                    "Case study",
                    "Experiment",
                    "User study",
                    "LLM evaluation",
                    "Design-based research",
                ],
            )
            target_keywords = st.text_area(
                "Keywords / topic statement",
                placeholder="e.g. I want to explore AI assistants for student-supervisor collaboration.",
                height=120,
            )

        submitted = st.form_submit_button("Run Matching", use_container_width=True)

    if submitted:
        profile = {
            "full_name": full_name,
            "degree_goal": degree_goal,
            "preferred_region": preferred_region,
            "academic_background": academic_background,
            "research_interests": research_interests,
            "methods": methods,
            "target_keywords": target_keywords,
        }
        st.session_state.student_profile = profile
        st.session_state.match_results = call_matching_backend(profile)
        st.session_state.profile_submitted = True
        go_to("results")

    if st.session_state.profile_submitted:
        st.info("A profile has already been submitted in this session. You can update it and run matching again.")


def render_results_page() -> None:
    st.markdown("## 2. Matching Results")
    st.write("This page presents ranked supervisors returned by the matching logic.")

    profile = st.session_state.student_profile
    if not profile:
        st.warning("No input profile found. Please complete the input page first.")
        if st.button("Back to Input", type="primary"):
            go_to("input")
        return

    col1, col2, col3 = st.columns([1.2, 1.2, 2.2])
    col1.metric("Applicant", profile.get("full_name") or "Anonymous")
    col2.metric("Degree", profile.get("degree_goal", "-"))
    col3.caption(f"Interests: {', '.join(profile.get('research_interests', [])) or 'Not provided'}")

    st.divider()
    results = st.session_state.match_results

    if not results:
        st.error("No mock results available.")
        return

    for supervisor in results:
        with st.container(border=True):
            top_col, action_col = st.columns([4, 1])
            with top_col:
                st.subheader(f"{supervisor.name} | {supervisor.match_score}%")
                st.write(f"{supervisor.title}, {supervisor.university}")
                st.caption(
                    f"{supervisor.location} | {', '.join(supervisor.research_areas)}"
                )
                st.write(f"Availability: {supervisor.availability}")
                st.write(f"Funding: {supervisor.funding}")
                st.write("Why matched:")
                for item in supervisor.highlights[:2]:
                    st.write(f"- {item}")
            with action_col:
                if st.button("View Details", key=f"detail_{supervisor.id}", use_container_width=True):
                    go_to("detail", supervisor.id)

    st.divider()
    if st.button("Back to Input", use_container_width=False):
        go_to("input")


def render_detail_page() -> None:
    st.markdown("## 3. Supervisor Detail")
    st.write("This page shows a deeper profile for one selected supervisor.")

    supervisor = get_supervisor_by_id(st.session_state.selected_supervisor_id)
    if not supervisor:
        st.warning("No supervisor selected. Please go back to the results page.")
        if st.button("Back to Results", type="primary"):
            go_to("results")
        return

    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader(supervisor.name)
        st.write(f"{supervisor.title}, {supervisor.university}")
        st.caption(supervisor.location)
    with col2:
        st.metric("Match Score", f"{supervisor.match_score}%")

    tab1, tab2, tab3 = st.tabs(["Overview", "Research Fit", "Contact"])

    with tab1:
        st.write(supervisor.bio)
        st.write("Availability")
        st.info(supervisor.availability)
        st.write("Funding")
        st.info(supervisor.funding)

    with tab2:
        st.write("Research Areas")
        st.write(", ".join(supervisor.research_areas))
        st.write("Methods")
        st.write(", ".join(supervisor.methods))
        st.write("Recent Topics")
        for topic in supervisor.recent_topics:
            st.write(f"- {topic}")
        st.write("Match Highlights")
        for item in supervisor.highlights:
            st.write(f"- {item}")

    with tab3:
        st.write(f"Email: {supervisor.email}")
        st.write(f"Website: {supervisor.personal_site}")
        st.caption("These contact fields are mock values for prototype demonstration.")

    action_left, action_right = st.columns(2)
    with action_left:
        if st.button("Back to Results", use_container_width=True):
            go_to("results")
    with action_right:
        if st.button("Start New Search", use_container_width=True):
            go_to("input")


def main() -> None:
    initialize_state()
    render_header()
    render_sidebar()

    page = st.session_state.page
    if page == "input":
        render_input_page()
    elif page == "results":
        render_results_page()
    elif page == "detail":
        render_detail_page()
    else:
        st.session_state.page = "input"
        st.rerun()

    with st.expander("Backend Integration Notes"):
        st.code(
            """# Replace the mock function with your real backend call
def call_matching_backend(profile: dict[str, Any]) -> list[Supervisor]:
    response = matching_service.rank_supervisors(profile)
    return [Supervisor(**item) for item in response]
""",
            language="python",
        )
        st.write(
            "Recommended contract: the frontend sends the applicant profile, and the backend returns "
            "a ranked list of supervisors with score, reasons, and detail fields."
        )


if __name__ == "__main__":
    main()
