
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

from database import (
    get_all_birthdays,
    add_birthday,
    delete_birthday,
    update_birthday
)

from utils import get_birthday_details, get_upcoming_birthdays


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Birthday Buddy",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background-color: #F7F8FC;
}
[data-testid="stSidebar"] {
    background-color: #18243A;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #18243A;
}
.subtitle {
    color: #718096;
    font-size: 15px;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #E8ECF3;
    box-shadow: 0 3px 12px rgba(0,0,0,0.04);
}
.metric-label {
    color: #718096;
    font-size: 14px;
}
.metric-value {
    color: #18243A;
    font-size: 30px;
    font-weight: 800;
}
.stButton button {
    border-radius: 9px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# DATA
# =====================================================

today = date.today()
birthdays = get_all_birthdays()

upcoming = get_upcoming_birthdays(
    birthdays, days=30, today=today
)

today_birthdays = [
    person for person in birthdays
    if get_birthday_details(person["dob"], today)["is_today"]
]

tomorrow_birthdays = [
    person for person in birthdays
    if get_birthday_details(person["dob"], today)["days_left"] == 1
]

next_seven_days = [
    person for person in upcoming
    if 2 <= person["days_left"] <= 7
]


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🎂 Birthday Buddy")
st.sidebar.caption("Never forget a special day!")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "➕ Add Birthday",
        "📋 All Birthdays",
        "🎉 Upcoming Birthdays",
        "⚙️ Manage Birthdays"
    ]
)

st.sidebar.divider()
st.sidebar.caption(f"Today: {today.strftime('%d %B %Y')}")
st.sidebar.caption(f"Total saved: {len(birthdays)} birthdays")


# =====================================================
# DASHBOARD
# =====================================================

if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">Birthday Dashboard 🎂</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">All your special days, beautifully organised.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("Total Birthdays", len(birthdays)),
        ("Birthdays Today", len(today_birthdays)),
        ("Coming in 7 Days", sum(
            p["days_left"] <= 7 for p in upcoming
        )),
        ("Coming in 30 Days", len(upcoming))
    ]

    for col, (label, value) in zip(
        [col1, col2, col3, col4], metrics
    ):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    # BIRTHDAY ALERTS

    st.subheader("🎉 Birthday Alerts")

    if today_birthdays:
        for person in today_birthdays:
            st.success(
                f"🎂 TODAY: Happy Birthday, {person['name']}! "
                "Don't forget to wish them!"
            )
    else:
        st.info("No birthdays today.")

    if tomorrow_birthdays:
        for person in tomorrow_birthdays:
            st.warning(
                f"⏰ TOMORROW: {person['name']}'s birthday is tomorrow!"
            )

    if next_seven_days:
        for person in next_seven_days:
            st.info(
                f"🎉 Coming soon: {person['name']} — "
                f"{person['days_left']} days remaining."
            )

    st.divider()

    # UPCOMING BIRTHDAYS

    st.subheader("⏳ Upcoming Birthdays")

    if upcoming:
        display_data = []

        for person in upcoming[:10]:
            countdown = (
                "TODAY 🎉"
                if person["days_left"] == 0
                else f"{person['days_left']} days"
            )

            display_data.append({
                "Name": person["name"],
                "Relationship": person["relationship"] or "-",
                "Birthday": person["next_birthday"].strftime("%d %b %Y"),
                "Turning": person["age"],
                "Countdown": countdown
            })

        st.dataframe(
            pd.DataFrame(display_data),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No upcoming birthdays in the next 30 days.")

    # =================================================
    # BIRTHDAY ANALYTICS
    # =================================================

    st.divider()
    st.header("📊 Birthday Analytics")
    st.caption(
        "Understand how birthdays are distributed across your contacts."
    )

    if birthdays:

        # Convert SQLite rows into normal dictionaries.
        analytics_df = pd.DataFrame(
            [dict(person) for person in birthdays]
        )

        analytics_df["DOB"] = pd.to_datetime(
            analytics_df["dob"],
            errors="coerce"
        )

        analytics_df = analytics_df.dropna(subset=["DOB"])

        if not analytics_df.empty:

            analytics_df["Month"] = (
                analytics_df["DOB"].dt.strftime("%B")
            )

            month_order = [
                "January", "February", "March",
                "April", "May", "June",
                "July", "August", "September",
                "October", "November", "December"
            ]

            monthly_counts = (
                analytics_df.groupby("Month")
                .size()
                .reindex(month_order, fill_value=0)
                .reset_index(name="Birthdays")
            )

            relationship_counts = (
                analytics_df["relationship"]
                .fillna("Other")
                .replace("", "Other")
                .value_counts()
                .reset_index()
            )

            relationship_counts.columns = [
                "Relationship", "Birthdays"
            ]

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:

                st.subheader("📅 Birthdays by Month")

                monthly_chart = px.bar(
                    monthly_counts,
                    x="Month",
                    y="Birthdays",
                    text="Birthdays",
                    color="Birthdays",
                    color_continuous_scale="Blues",
                    category_orders={"Month": month_order}
                )

                monthly_chart.update_layout(
                    xaxis_title="Month",
                    yaxis_title="Number of Birthdays",
                    showlegend=False,
                    coloraxis_showscale=False,
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    margin=dict(l=10, r=10, t=30, b=10)
                )

                monthly_chart.update_traces(
                    textposition="outside"
                )

                st.plotly_chart(
                    monthly_chart,
                    use_container_width=True
                )

            with chart_col2:

                st.subheader("👥 Relationship Breakdown")

                relationship_chart = px.pie(
                    relationship_counts,
                    names="Relationship",
                    values="Birthdays",
                    hole=0.55
                )

                relationship_chart.update_traces(
                    textposition="inside",
                    textinfo="label+percent"
                )

                relationship_chart.update_layout(
                    showlegend=True,
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    margin=dict(l=10, r=10, t=30, b=10)
                )

                st.plotly_chart(
                    relationship_chart,
                    use_container_width=True
                )

        else:
            st.info("No valid birthday dates available for analytics.")

    else:
        st.info(
            "Add some birthdays to unlock your dashboard analytics."
        )


# =====================================================
# ADD BIRTHDAY
# =====================================================

elif page == "➕ Add Birthday":

    st.title("➕ Add a Birthday")
    st.caption("Add someone special to your birthday list.")

    with st.form("add_birthday_form", clear_on_submit=True):

        name = st.text_input("Full Name *")

        dob = st.date_input(
            "Date of Birth *",
            value=date(1990, 1, 1),
            min_value=date(1900, 1, 1),
            max_value=today
        )

        relationship = st.selectbox(
            "Relationship",
            ["Family", "Friend", "Colleague", "Relative", "Other"]
        )

        phone = st.text_input("Phone Number (Optional)")
        notes = st.text_area("Notes (Optional)")

        submitted = st.form_submit_button(
            "💾 Save Birthday",
            use_container_width=True
        )

        if submitted:

            if not name.strip():
                st.error("Please enter a name.")

            elif dob > today:
                st.error("Date of birth cannot be in the future.")

            else:
                add_birthday(
                    name.strip(),
                    dob.isoformat(),
                    relationship,
                    phone.strip(),
                    notes.strip()
                )

                st.success(f"Birthday added for {name}!")
                st.rerun()


# =====================================================
# ALL BIRTHDAYS
# =====================================================

elif page == "📋 All Birthdays":

    st.title("📋 All Birthdays")

    if birthdays:

        search = st.text_input("🔍 Search by name")

        filtered = [
            person for person in birthdays
            if search.lower() in person["name"].lower()
        ]

        display_data = []

        for person in filtered:

            details = get_birthday_details(
                person["dob"], today
            )

            display_data.append({
                "Name": person["name"],
                "Date of Birth": person["dob"],
                "Relationship": person["relationship"] or "-",
                "Next Birthday": details["next_birthday"].strftime("%d %b %Y"),
                "Turning": details["age"],
                "Days Left": details["days_left"]
            })

        st.dataframe(
            pd.DataFrame(display_data),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Showing {len(filtered)} of {len(birthdays)} birthdays."
        )

    else:
        st.info(
            "No birthdays added yet. Start by adding your first birthday!"
        )

# =====================================================
# UPCOMING BIRTHDAYS
# =====================================================

elif page == "🎉 Upcoming Birthdays":

    st.title("🎉 Upcoming Birthdays")

    period = st.selectbox(
        "Show birthdays within",
        [7, 15, 30, 60, 90],
        index=2,
        format_func=lambda x: f"Next {x} days"
    )

    filtered = get_upcoming_birthdays(
        birthdays,
        days=period,
        today=today
    )

    if filtered:

        for person in filtered:

            countdown = (
                "🎉 TODAY!"
                if person["days_left"] == 0
                else f"⏳ {person['days_left']} days remaining"
            )

            with st.container(border=True):

                st.subheader(f"🎂 {person['name']}")

                st.write(
                    f"**Birthday:** "
                    f"{person['next_birthday'].strftime('%d %B %Y')}"
                )

                st.write(f"**Turning:** {person['age']}")

                st.write(
                    f"**Relationship:** "
                    f"{person['relationship'] or '-'}"
                )

                st.info(countdown)

    else:

        st.info(
            f"No birthdays in the next {period} days."
        )


# =====================================================
# MANAGE BIRTHDAYS
# =====================================================

elif page == "⚙️ Manage Birthdays":

    st.title("⚙️ Manage Birthdays")
    st.caption("Edit or delete existing birthday records.")

    if birthdays:

        options = {
            f"{person['name']} (ID: {person['id']})": person
            for person in birthdays
        }

        selected_label = st.selectbox(
            "Select a person",
            list(options.keys())
        )

        selected = options[selected_label]

        with st.form("edit_birthday_form"):

            edit_name = st.text_input(
                "Name",
                value=selected["name"]
            )

            edit_dob = st.date_input(
                "Date of Birth",
                value=date.fromisoformat(selected["dob"]),
                min_value=date(1900, 1, 1),
                max_value=today
            )

            relationships = [
                "Family",
                "Friend",
                "Colleague",
                "Relative",
                "Other"
            ]

            current_relationship = (
                selected["relationship"] or "Other"
            )

            edit_relationship = st.selectbox(
                "Relationship",
                relationships,
                index=(
                    relationships.index(current_relationship)
                    if current_relationship in relationships
                    else 4
                )
            )

            edit_phone = st.text_input(
                "Phone",
                value=selected["phone"] or ""
            )

            edit_notes = st.text_area(
                "Notes",
                value=selected["notes"] or ""
            )

            save = st.form_submit_button(
                "💾 Update Birthday",
                use_container_width=True
            )

            if save:

                if not edit_name.strip():

                    st.error("Name cannot be empty.")

                elif edit_dob > today:

                    st.error("Date of birth cannot be in the future.")

                else:

                    update_birthday(
                        selected["id"],
                        edit_name.strip(),
                        edit_dob.isoformat(),
                        edit_relationship,
                        edit_phone.strip(),
                        edit_notes.strip()
                    )

                    st.success(
                        "Birthday updated successfully!"
                    )

                    st.rerun()

        st.divider()

        st.subheader("🗑️ Delete Birthday")

        confirm = st.checkbox(
            f"I want to delete {selected['name']}'s birthday."
        )

        if st.button(
            "Delete Birthday",
            disabled=not confirm,
            type="primary"
        ):

            delete_birthday(selected["id"])

            st.success("Birthday deleted successfully!")
            st.rerun()

    else:

        st.info(
            "No birthday records available to manage."
        )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "🎂 Birthday Buddy | Made with Python, Streamlit & SQLite"
)
