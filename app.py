
import json
import io
import csv
import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="AlfaLabs DTP", layout="wide")

# ------------------------
# NAVIGATION (burger menu)
# ------------------------
AREAS = {
    "Summary": "summary",
    "3.1 Leadership & Governance Practices": "3_1",
    "3.2 Strategy & Policy": "3_2",
    "3.3 Ethics, Risk & Compliance": "3_3",
    "3.4 Data & Analytics": "3_4",
    "3.5 Teaching & Learning Practices": "3_5",
    "3.6 Content & Curricula": "3_6",
    "3.7 Infrastructure": "3_7",
    "3.8 Student & Staff Support": "3_8",
    "3.9 Partnerships & Ecosystem": "3_9",
}

with st.sidebar:
    st.markdown("### ☰ Areas")
    sel_label = st.radio("Select area", list(AREAS.keys()), label_visibility="collapsed")


# ------------------------
# 3.7 Infrastructure page
# ------------------------
def render_area_3_7():
    st.title("3.7 Infrastructure — Prototype (AlfaLabs DTP)")

    # 📖 Area Overview
    with st.expander("📖 Area Overview"):
        st.markdown("""
The infrastructure domain encompasses the foundational technical environment necessary to support the responsible, scalable, and inclusive use of artificial intelligence (AI) in higher education. It includes physical and virtual computing resources (e.g. GPUs, servers), networking, cloud services, data storage, AI platforms and software tools, system integration, and long-term maintenance capabilities.

This infrastructure supports all core institutional functions—teaching, learning, research, and administration. Its quality and accessibility directly influence the institution’s ability to host, develop, deploy, and sustain AI-driven solutions.

Without robust and future-ready infrastructure, most aspects of digital transformation—including data analytics, smart services, or AI-supported teaching—cannot be effectively implemented or scaled. A mature infrastructure environment is a key enabler of institutional innovation, allowing for experimentation while ensuring long-term operational sustainability.

This area is also closely aligned with broader European digital transformation priorities, including the Digital Decade targets and the evolving regulatory landscape for AI and data governance. Institutions with a strong infrastructure backbone are better positioned to participate in cross-border initiatives, adopt emerging technologies, and meet future demands for secure and ethical AI integration.
""")

    st.info("**Critical items** are marked with a red dot (🔴). Actions unlock when **either** (a) no critical items are 0 **or** (b) all required foundational actions are checked.")

    # Anchors for 0/1/2
    ANCHORS = {
        0: "Absent / ad hoc / fragmented",
        1: "Partial / piloted / limited scope",
        2: "Operational at scale / reliable / institution-wide"
    }

    # Seven maturity items (3.7.2)
    ITEMS = [
        {"id": "i1", "label": "Availability of AI-ready computing resources (GPUs/HPC/hybrid)", "critical": True},
        {"id": "i2", "label": "Secure access to cloud-based AI platforms", "critical": True},
        {"id": "i3", "label": "Integration of AI tools with core systems (LMS, SIS, library)", "critical": False},
        {"id": "i4", "label": "Existence of a dedicated and sustainable budget for AI/IT infrastructure", "critical": True},
        {"id": "i5", "label": "IT personnel trained to support AI-specific systems", "critical": False},
        {"id": "i6", "label": "Inclusive and equitable access to infrastructure", "critical": True},
        {"id": "i7", "label": "Data architecture and infrastructure aligned with legal, ethical, and AI-specific requirements", "critical": True},
    ]

    # Level thresholds (3.7.2)
    def level_from_score(score: int) -> str:
        if 0 <= score <= 5: return "Emerging"
        if 6 <= score <= 10: return "Established"
        return "Enhanced"  # 11–14

    # Foundational actions
    FOUNDATIONAL_ACTIONS = {
        "f_compute": "Conduct a comprehensive infrastructure audit and identify gaps in AI-ready computing resources. Ask questions and interview all employees that have anything to do with the IT infrastructure.",
        "f_cloud":   "Establish secure, managed access to cloud-based AI platforms with appropriate security controls. If possible, use your school credentials for log in to ensure high usability and simplicity.",
        "f_budget":  "Allocate and maintain a dedicated, sustainable budget line for AI/IT infrastructure with multi-year planning. Includes attending the budget meetings and planning sessions at HEI or higher levels.",
        "f_access":  "Implement and monitor policies to ensure inclusive and equitable access to infrastructure for students and staff aligned with HEI rules, legal and other local and/or global laws/rules.",
        "f_policy":  "Align data architecture and infrastructure with legal, ethical, and AI-specific requirements (e.g. GDPR) and other rules defined by your HEI.",
    }

    # Mapping: critical maturity items → required foundational actions
    CRITICAL_TO_FOUNDATIONS = {
        "i1": ["f_compute"],
        "i2": ["f_cloud"],
        "i4": ["f_budget"],
        "i6": ["f_access"],
        "i7": ["f_policy"],
    }

    # Level-based actions (3.7.3)
    ACTIONS = {
        "Emerging": [
            "Run baseline infrastructure audit and risk assessment.",
            "Launch pilot access to GPU/AI environment for one faculty/lab.",
            "Stand up cross-functional governance (CIO + academic + security).",
            "Set initial training plan for IT staff supporting AI stacks.",
            "Draft accessibility minimums (multi-platform, assistive tech).",
        ],
        "Established": [
            "Expand cloud AI access with SSO and quotas across departments.",
            "Integrate AI services with LMS/SIS; publish integration roadmap.",
            "Introduce recurring budget lines incl. cloud credits & maintenance.",
            "Roll out onboarding & accessibility policy to all faculties.",
            "Implement data management guidelines & periodic compliance checks.",
        ],
        "Enhanced": [
            "Implement monitoring & predictive maintenance of AI infra.",
            "Stand up an AI competence center (certified experts, helpdesk SLAs).",
            "Operate AI innovation hubs / living labs with shared infra.",
            "Track energy efficiency & sustainability (green AI benchmarks).",
            "Multi-year financial planning with transparency reporting.",
        ],
    }

    # ---- KPI CATALOG (11 KPIs) ----
    KPI_CATALOG = {
        "kpi_access": {
            "label": "% of students & staff with access to AI-ready environments",
            "unit": "%", "type": "num", "dir": "ge",
            "thresholds": {"Emerging": 30, "Established": 70, "Enhanced": 100},
            "owner": "Head of IT / Digital Services",
        },
        "kpi_cloud": {
            "label": "Number of cloud-based AI projects executed annually",
            "unit": "", "type": "num", "dir": "ge",
            "thresholds": {"Emerging": 2, "Established": 10, "Enhanced": 25},
            "owner": "Head of IT / Digital Services",
        },
        "kpi_uptime": {
            "label": "Infrastructure uptime during critical usage periods",
            "unit": "%", "type": "num", "dir": "ge",
            "thresholds": {"Emerging": 95, "Established": 98, "Enhanced": 99.5},
            "owner": "Head of IT / Digital Services",
        },
        "kpi_courses": {
            "label": "Number of courses/research projects supported by AI infrastructure",
            "unit": "", "type": "num", "dir": "ge",
            "thresholds": {"Emerging": 5, "Established": 20, "Enhanced": 50},
            "owner": "Head of IT / Digital Services",
        },
        "kpi_support": {
            "label": "Average response time of IT support for AI systems (hours)",
            "unit": "h", "type": "num", "dir": "le",
            "thresholds": {"Emerging": 48, "Established": 24, "Enhanced": 8},
            "owner": "Head of IT / Digital Services",
        },
        "kpi_roi": {
            "label": "Cost-effectiveness / ROI of AI infrastructure (annual review)",
            "unit": "", "type": "cat",
            "options": ["Baseline review", "ROI improvement plan in place", "ROI targets met or exceeded"],
            "thresholds": {"Emerging": "Baseline review","Established": "ROI improvement plan in place","Enhanced": "Targets met or exceeded"},
            "owner": "Chief Information Officer (CIO)",
        },
        "kpi_storage": {
            "label": "Data storage growth rate for AI projects (TB/year)",
            "unit": "", "type": "cat",
            "options": ["Baseline measured", "Monitored and forecasted", "Optimized and sustainable"],
            "thresholds": {"Emerging": "Baseline measured","Established": "Monitored and forecasted","Enhanced": "Optimized and sustainable"},
            "owner": "Head of IT / Digital Services; AI Task Force / Digital Transformation Committee",
        },
        "kpi_security": {
            "label": "Security incident rate related to AI infrastructure (per year)",
            "unit": "", "type": "num", "dir": "le",
            "thresholds": {"Emerging": 3, "Established": 1, "Enhanced": 0},
            "owner": "IT Security and Data Compliance Officer",
        },
        "kpi_satisfaction": {
            "label": "User satisfaction with AI infrastructure (survey, %)",
            "unit": "%", "type": "num", "dir": "ge",
            "thresholds": {"Emerging": 60, "Established": 75, "Enhanced": 90},
            "owner": "Accessibility & Inclusion Officer; AI Task Force / Digital Transformation Committee",
        },
        "kpi_collab": {
            "label": "Number of interdisciplinary collaborations enabled by AI infrastructure",
            "unit": "", "type": "num", "dir": "ge",
            "thresholds": {"Emerging": 1, "Established": 5, "Enhanced": 10},
            "owner": "AI Task Force / Digital Transformation Committee; Faculty & Department Heads",
        },
        "kpi_carbon": {
            "label": "Carbon footprint / energy consumption of AI infrastructure (annual report)",
            "unit": "", "type": "cat",
            "options": ["Baseline report", "Reduction plan in place", "Targets met or exceeded"],
            "thresholds": {"Emerging": "Baseline report","Established": "Reduction plan in place","Enhanced": "Targets met or exceeded"},
            "owner": "Head of IT / Digital Services",
        },
    }

    KPI_BY_LEVEL = {
        "Emerging": list(KPI_CATALOG.keys()),
        "Established": list(KPI_CATALOG.keys()),
        "Enhanced": list(KPI_CATALOG.keys()),
    }

    OWNERS = [
        "CIO", "Director of IT / Digital Services", "IT Security & Data Compliance Officer",
        "Accessibility & Inclusion Officer", "Faculty/Dept Head", "AI Task Force",
        "Procurement/Finance (CFO)", "External Provider", "Student/Staff Rep"
    ]

    # --- STATE ---
    if "scores" not in st.session_state:
        st.session_state.scores = {it["id"]: 0 for it in ITEMS}
    if "evidence" not in st.session_state:
        st.session_state.evidence = {it["id"]: "" for it in ITEMS}
    if "owner" not in st.session_state:
        st.session_state.owner = {it["id"]: OWNERS[0] for it in ITEMS}
    if "foundations_done" not in st.session_state:
        st.session_state.foundations_done = {k: False for k in FOUNDATIONAL_ACTIONS.keys()}
    if "evidence_files" not in st.session_state:
        st.session_state.evidence_files = {it["id"]: [] for it in ITEMS}
    if "kpi_current" not in st.session_state:
        st.session_state.kpi_current = {}

    # Reset form button
    if st.button("Reset 3.7 form"):
        st.session_state.scores = {it["id"]: 0 for it in ITEMS}
        st.session_state.evidence = {it["id"]: "" for it in ITEMS}
        st.session_state.owner = {it["id"]: OWNERS[0] for it in ITEMS}
        st.session_state.foundations_done = {k: False for k in FOUNDATIONAL_ACTIONS.keys()}
        st.session_state.kpi_current = {}
        st.session_state.evidence_files = {it["id"]: [] for it in ITEMS}
        if hasattr(st, "rerun"):
            st.rerun()
        else:
            st.experimental_rerun()

    st.markdown(
        "This page captures the **3.7.2 maturity matrix**, computes the **score & level**, "
        "and provides **foundational actions** and **level-based actions** with robust, responsive gating."
    )

    # -------- Matrix UI --------
    with st.container():
        st.subheader("3.7.2 Maturity Matrix (Self-assessment)")
        st.markdown("""
For each item/statement in the following table, select: **[0] Not in place | [1] Partially in place | [2] Fully in place** providing also clear evidence for the suggested score and owner responsible for this item. Examples for evidence and owner are provided within the table below. **Note that items which are marked as Critical need to be implemented before approaching to higher maturity level (necessary/minimum conditions).**
""")
        st.caption("Scoring anchors — 0: Absent/ad hoc • 1: Partial/pilot • 2: Operational at scale")
        st.caption("Legend: 🟢 On track • 🟡 Near target • 🔴 Behind (used in KPI section)")

        cols = st.columns([3, 2, 2, 3, 2])  # label | score | owner | evidence | files
        cols[0].markdown("**Item**")
        cols[1].markdown("**Score (0–2)**")
        cols[2].markdown("**Owner**")
        cols[3].markdown("**Evidence / Note**")
        cols[4].markdown("**Evidence files**")

        for it in ITEMS:
            c1, c2, c3, c4, c5 = st.columns([3, 2, 2, 3, 2])
            label = it["label"] + ("  🔴" if it["critical"] else "")
            c1.write(label)

            with c2:
                st.session_state.scores[it["id"]] = st.radio(
                    f"score_{it['id']}", [0, 1, 2],
                    index=st.session_state.scores[it["id"]],
                    format_func=lambda v: f"{v} — {ANCHORS[v]}",
                    horizontal=True, label_visibility="collapsed", key=f"score_{it['id']}"
                )
            with c3:
                st.session_state.owner[it["id"]] = st.selectbox(
                    f"owner_{it['id']}", OWNERS, index=OWNERS.index(st.session_state.owner[it["id"]]),
                    label_visibility="collapsed", key=f"owner_{it['id']}"
                )
            with c4:
                st.session_state.evidence[it["id"]] = st.text_input(
                    f"evidence_{it['id']}", value=st.session_state.evidence[it["id"]],
                    placeholder="Link/file ref + short note", label_visibility="collapsed", key=f"evidence_{it['id']}"
                )
            with c5:
                up = st.file_uploader("Upload", type=["pdf","doc","docx","xls","xlsx","png","jpg"], key=f"file_{it['id']}", label_visibility="collapsed")
                if up is not None:
                    st.session_state.evidence_files[it["id"]].append( (up.name, up.read()) )
                files_list = st.session_state.evidence_files[it["id"]]
                if files_list:
                    st.caption(", ".join([n for (n,_) in files_list]))

    # 👥 Roles expander
    with st.expander("👥 Role Descriptions (KPI Owners)"):
        st.markdown("""
- **Chief Information Officer (CIO):** Oversees the overall infrastructure strategy and ensures alignment with institutional digital transformation objectives. Responsible for budget planning, long-term sustainability, and strategic vendor engagement.  
- **Head of IT department / Digital Services:** Leads the implementation, integration, and operational management of AI infrastructure. Coordinates technical support, procurement, and system reliability. Helps with budgeting.  
- **AI Task Force / Digital Transformation Committee:** Provides strategic guidance, defines priorities, and validates the infrastructure roadmap. Ensures alignment with user needs across teaching, research, and administration.  
- **Faculty and Department Heads:** Identify infrastructure needs for teaching and research. Act as liaisons between academic users and technical teams. Provide feedback on system effectiveness. Manage budgets.  
- **Procurement and Finance Units:** Manage infrastructure-related purchases, licensing, and vendor contracts. Ensure value for money, regulatory compliance, and transparent reporting.  
- **External Providers (e.g. Cloud Vendors, Hosting Partners):** Deliver technical platforms and services. Ensure SLA adherence, security compliance, and service continuity. Collaborate on integration and support.  
- **IT Security and Data Compliance Officer:** Ensures AI infrastructure meets cybersecurity, data protection, and ethical compliance requirements. Coordinates risk assessments and incident response.  
- **Accessibility and Inclusion Officer (if applicable):** Ensures infrastructure accommodates the needs of users with disabilities or other accessibility requirements. Advises on inclusive design and access policies.  
- **Student and Staff Representatives:** Provide user feedback, help identify usability issues, and support co-creation of infrastructure policies or usage guidelines.  
""")

    # -------- Calculations --------
    total_score = sum(st.session_state.scores.values())
    level = level_from_score(total_score)

    # Identify critical zeros & required foundations
    critical_zero_ids = [it["id"] for it in ITEMS if it["critical"] and st.session_state.scores[it["id"]] == 0]
    required_foundations = sorted({ fid for cid in critical_zero_ids for fid in CRITICAL_TO_FOUNDATIONS.get(cid, []) if fid in FOUNDATIONAL_ACTIONS })

    # Progress indicator
    num_items = len(ITEMS)
    score_progress = sum(1 for it in ITEMS if st.session_state.scores[it["id"]] > 0) / num_items
    evidence_progress = sum(1 for it in ITEMS if st.session_state.evidence[it["id"]].strip()) / num_items
    st.progress(min(1.0, (0.6*score_progress + 0.4*evidence_progress)), text=f"Matrix completion (scores & evidence): {int((0.6*score_progress + 0.4*evidence_progress)*100)}%")

    st.markdown("---")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Area score (0–14)", total_score)
    m2.metric("Maturity level", level)
    m3.metric("Critical items at 0", len(critical_zero_ids))
    m4.metric("Foundations needed", "Yes" if critical_zero_ids else "No")

    # Radar chart
    st.subheader("Maturity profile (radar)")
    categories = [it["label"] for it in ITEMS]
    scores = [st.session_state.scores[it["id"]] for it in ITEMS]
    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(r=scores + [scores[0]], theta=categories + [categories[0]], fill='toself', name='Score'))
    fig_radar.update_polars(radialaxis=dict(visible=True, range=[0,2]))
    st.plotly_chart(fig_radar, use_container_width=True)

    # -------- Foundational actions (shown when needed) --------
    foundations_checked = {}
    if critical_zero_ids:
        st.warning("At least one **critical** item is scored **0**. Complete the required foundational actions below **or** raise the score to ≥1 to unlock level-based actions.")
        st.subheader("Required foundational actions")
        with st.expander("🛠 Build the Action Plan"):
            st.markdown("""
Before approaching to higher level of maturity in the infrastructure AI DTP area, the critical items from 3.7.2 need to be fully implemented. For each critical item the necessary action needs to be specified to be performed (see table below). From the list of foundational actions only those will be included in particular XY university case, which are scored less than 2.
""")

        for fid in required_foundations:
            label = FOUNDATIONAL_ACTIONS.get(fid, fid)
            # Show the checkbox and update state immediately
            new_val = st.checkbox(label, value=st.session_state.foundations_done.get(fid, False), key=f"fa_{fid}")
            st.session_state.foundations_done[fid] = bool(new_val)
            foundations_checked[fid] = bool(new_val)

        done_count = sum(1 for fid in required_foundations if st.session_state.foundations_done.get(fid, False))
        st.caption(f"Foundations completed: **{done_count}/{len(required_foundations)}**")

    # >>> Recompute AFTER checkboxes (fix for gating timing) <<<
    if critical_zero_ids:
        # If there are critical zeros, only unlock if every required foundation is checked and at least one foundation exists per critical
        has_mapping_for_all_criticals = all(any(f in FOUNDATIONAL_ACTIONS for f in CRITICAL_TO_FOUNDATIONS.get(cid, [])) for cid in critical_zero_ids)
        all_foundations_done = (len(required_foundations) > 0) and all(st.session_state.foundations_done.get(fid, False) for fid in required_foundations) and has_mapping_for_all_criticals
        unlock_actions = all_foundations_done
    else:
        # No critical zeros -> unlocked
        unlock_actions = True

    # Optional: small debug
    with st.expander("🐞 Gating debug (optional)"):
        st.write({
            "critical_zero_ids": critical_zero_ids,
            "required_foundations": required_foundations,
            "foundations_done_state": {fid: st.session_state.foundations_done.get(fid, False) for fid in required_foundations},
            "unlock_actions": unlock_actions
        })

    # -------- 3.7.3 Actions for level --------
    st.markdown("---")
    st.subheader(f"3.7.3 Actions for level: {level}")
    if unlock_actions:
        st.caption("Suggested actions aligned with your current level.")
        for a in ACTIONS[level]:
            st.checkbox(a, key=f"act_{level}_{a}")
    else:
        st.info("Actions will appear once all critical items are scored **≥ 1** or all required foundational actions are completed.")

    # -------- 3.7.5 KPI Preview --------
    st.markdown("---")
    st.subheader("3.7.5 KPI Preview (level-specific)")
    with st.expander("📊 KPI Information"):
        st.markdown("""
The following table presents all KPIs used in subsections 3.7.2 and 3.7.3 and for each of them three target values, necessary to for achieving particular maturity level. For each KPI also the corresponding owner needs to be specified.
""")
        st.caption("Legend: 🟢 On track • 🟡 Near target • 🔴 Behind")

    visible_kpis = KPI_BY_LEVEL[level]
    for kpi_id in visible_kpis:
        meta = KPI_CATALOG[kpi_id]
        label = meta["label"]
        unit = meta.get("unit", "")
        ktype = meta["type"]
        target = meta["thresholds"][level]

        c1, c2, c3, c4 = st.columns([4, 2, 2, 2])
        c1.markdown(f"**{label}**")
        c1.caption(f"Owner: {meta.get('owner','')}")

        if ktype == "num":
            cur_val = st.session_state.kpi_current.get(kpi_id, 0.0)
            c2.metric("Target", f"{target}{unit}" if unit else f"{target}")
            st.session_state.kpi_current[kpi_id] = c3.number_input(
                "Current", value=float(cur_val) if isinstance(cur_val, (int, float, str)) and str(cur_val) != "" else 0.0,
                step=1.0, key=f"kpi_c_{kpi_id}", label_visibility="collapsed"
            )
            cur = float(st.session_state.kpi_current[kpi_id])
            if meta["dir"] == "ge":
                if cur >= float(target): emoji, status = "🟢", "On track"
                elif cur >= 0.9 * float(target): emoji, status = "🟡", "Near target"
                else: emoji, status = "🔴", "Behind"
            else:
                if cur <= float(target): emoji, status = "🟢", "On track"
                elif cur <= 1.1 * float(target): emoji, status = "🟡", "Near target"
                else: emoji, status = "🔴", "Behind"
            c4.markdown(f"**{emoji} {status}**")
            if unit:
                c3.caption(unit)
        else:
            options = meta["options"]
            target_label = target
            cur_label = st.session_state.kpi_current.get(kpi_id, options[0])
            if cur_label not in options:
                cur_label = options[0]
            st.session_state.kpi_current[kpi_id] = c3.selectbox(
                "Current", options, index=options.index(cur_label),
                key=f"kpi_c_{kpi_id}", label_visibility="collapsed"
            )
            c2.metric("Target", target_label)
            ci, ti = options.index(st.session_state.kpi_current[kpi_id]), options.index(target_label)
            if ci >= ti: emoji, status = "🟢", "On track"
            elif ci == ti - 1: emoji, status = "🟡", "Near target"
            else: emoji, status = "🔴", "Behind"
            c4.markdown(f"**{emoji} {status}**")

    # -------- Exports --------
    st.markdown("---")
    st.subheader("Exports")
    # Matrix CSV
    output_matrix = io.StringIO()
    writer = csv.writer(output_matrix)
    writer.writerow(["Item", "Critical", "Score", "Owner", "Evidence", "Evidence files"])
    for it in ITEMS:
        files_list = st.session_state.evidence_files[it["id"]]
        writer.writerow([
            it["label"],
            "Yes" if it["critical"] else "No",
            st.session_state.scores[it["id"]],
            st.session_state.owner[it["id"]],
            st.session_state.evidence[it["id"]],
            "; ".join([n for (n,_) in files_list])
        ])
    st.download_button("Save Matrix CSV", data=output_matrix.getvalue().encode("utf-8"), file_name="infra_matrix.csv", mime="text/csv")

    # KPI CSV
    output_kpi = io.StringIO()
    writer = csv.writer(output_kpi)
    writer.writerow(["KPI", "Type", "Direction", "Target (Level)", "Target", "Current", "Owner"])
    for kpi_id in visible_kpis:
        meta = KPI_CATALOG[kpi_id]
        ktype = meta["type"]
        target = meta["thresholds"][level]
        current = st.session_state.kpi_current.get(kpi_id, "" if ktype=="cat" else 0)
        writer.writerow([
            meta["label"], ktype, meta.get("dir",""), level, target, current, meta.get("owner","")
        ])
    st.download_button("Save KPIs CSV", data=output_kpi.getvalue().encode("utf-8"), file_name="infra_kpis.csv", mime="text/csv")

    st.markdown("---")
    st.subheader("Next steps / Export snapshot")
    snapshot = {
        "scores": st.session_state.scores,
        "level": level,
        "critical_zero_items": [it["label"] for it in [x for x in ITEMS if x['critical'] and st.session_state.scores[x['id']] == 0]],
        "foundations_done": {k: v for k, v in st.session_state.foundations_done.items()},
        "owners": st.session_state.owner,
        "evidence": st.session_state.evidence,
        "kpi_current": st.session_state.kpi_current,
        "evidence_files_names": {iid: [n for (n,_) in st.session_state.evidence_files[iid]] for iid in st.session_state.evidence_files},
    }
    buf = io.BytesIO(json.dumps(snapshot, indent=2).encode("utf-8"))
    st.download_button("Download 3.7 snapshot (JSON)", data=buf, file_name="infra_3_7_snapshot.json", mime="application/json")


# ------------------------
# Summary page
# ------------------------
def _area_score_from_state():
    scores = st.session_state.get("scores", {})
    return sum(scores.values()) if scores else 0

def _area_level(score: int):
    if 0 <= score <= 5: return "Emerging"
    if 6 <= score <= 10: return "Established"
    return "Enhanced"

def render_summary():
    st.title("Summary")
    st.caption("Overall snapshot based on areas filled so far. (Prototype focuses on 3.7 Infrastructure.)")

    area_labels = ["3.7 Infrastructure"]
    area_scores = [_area_score_from_state()]  # 0–14
    area_levels = [_area_level(area_scores[0])]

    # Baseline compliance check for 3.7
    critical_labels = []
    critical_items = {"i1": "AI-ready compute","i2": "Secure cloud access","i4": "Dedicated budget","i6": "Inclusive access","i7": "Data & compliance"}
    ss_scores = st.session_state.get("scores", {})
    for iid, label in critical_items.items():
        if ss_scores.get(iid, 0) == 0:
            critical_labels.append(label)

    st.subheader("Overall maturity")
    c1, c2 = st.columns([2, 1])
    with c1:
        fig = go.Figure(data=[go.Bar(x=area_labels, y=area_scores, text=area_levels, textposition="outside")])
        fig.update_yaxes(range=[0, 14], title="Score (0–14)")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        st.metric("3.7 Score", area_scores[0])
        st.metric("3.7 Level", area_levels[0])
        st.metric("Critical gaps", len(critical_labels))

    st.subheader("3.7 Radar overview")
    items_for_radar = ["AI-ready compute", "Secure cloud", "Core integration", "Budget", "IT personnel", "Inclusive access", "Data & compliance"]
    radar_scores = [st.session_state.get("scores", {}).get(f"i{i}", 0) for i in range(1,8)]
    fig_radar2 = go.Figure()
    fig_radar2.add_trace(go.Scatterpolar(r=radar_scores + [radar_scores[0]], theta=items_for_radar + [items_for_radar[0]], fill='toself', name='Score'))
    fig_radar2.update_polars(radialaxis=dict(visible=True, range=[0,2]))
    st.plotly_chart(fig_radar2, use_container_width=True)

    if critical_labels:
        st.warning("Baseline not met in 3.7 for: " + ", ".join(critical_labels))

    st.markdown("---")
    st.subheader("Export / Import")
    snapshot = {"areas": {"3.7": {"scores": st.session_state.get("scores", {}),"owners": st.session_state.get("owner", {}),"evidence": st.session_state.get("evidence", {}),"foundations_done": st.session_state.get("foundations_done", {}),"kpi_current": st.session_state.get("kpi_current", {})}}}
    st.download_button("Download current snapshot (JSON)", data=json.dumps(snapshot, indent=2).encode("utf-8"), file_name="alfa_snapshot.json", mime="application/json")

    uploaded = st.file_uploader("Load snapshot (JSON)", type=["json"])
    if uploaded:
        try:
            data = json.loads(uploaded.read().decode("utf-8"))
            infra = data.get("areas", {}).get("3.7", {})
            st.session_state.scores = infra.get("scores", st.session_state.get("scores", {}))
            st.session_state.owner = infra.get("owners", st.session_state.get("owner", {}))
            st.session_state.evidence = infra.get("evidence", st.session_state.get("evidence", {}))
            st.session_state.foundations_done = infra.get("foundations_done", st.session_state.get("foundations_done", {}))
            st.session_state.kpi_current = infra.get("kpi_current", st.session_state.get("kpi_current", {}))
            st.success("Snapshot loaded.")
        except Exception as e:
            st.error(f"Failed to load snapshot: {e}")

    st.markdown("---")
    st.subheader("Compare with a previous snapshot (optional)")
    prev = st.file_uploader("Upload previous 3.7 snapshot (JSON) for comparison", type=["json"], key="comp_prev")
    if prev:
        try:
            prev_data = json.loads(prev.read().decode("utf-8"))
            if "scores" in prev_data:
                prev_scores = prev_data.get("scores", {})
            else:
                prev_scores = prev_data.get("areas", {}).get("3.7", {}).get("scores", {})
            cur_scores = st.session_state.get("scores", {})
            rows = []
            for i in range(1,8):
                iid = f"i{i}"
                rows.append((iid, cur_scores.get(iid,0), prev_scores.get(iid,0), cur_scores.get(iid,0)-prev_scores.get(iid,0)))
            st.table({"Item": [r[0] for r in rows],"Current": [r[1] for r in rows],"Previous": [r[2] for r in rows],"Δ": [r[3] for r in rows]})
        except Exception as e:
            st.error(f"Failed to compare: {e}")


# ------------------------
# Placeholders for other areas
# ------------------------
def render_placeholder(area_label: str):
    st.title(area_label)
    st.info("Placeholder page — coming soon. The structure will mirror 3.7 (matrix → actions → KPIs).")


# ------------------------
# Router
# ------------------------
area_code = AREAS[sel_label]
if area_code == "3_7":
    render_area_3_7()
elif area_code == "summary":
    render_summary()
else:
    render_placeholder(sel_label)
