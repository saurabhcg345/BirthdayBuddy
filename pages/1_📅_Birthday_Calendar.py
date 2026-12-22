
import streamlit as st
import calendar
from datetime import date
from database import get_all_birthdays

st.set_page_config(
    page_title="Birthday Calendar",
    page_icon="📅",
    layout="wide"
)

st.title("📅 Birthday Calendar")
st.caption("A monthly view of all your special days.")

birthdays = get_all_birthdays()

today = date.today()

col1, col2 = st.columns(2)

with col1:
    selected_year = st.selectbox(
        "Year",
        [today.year, today.year + 1, today.year + 2]
    )

with col2:
    selected_month = st.selectbox(
        "Month",
        list(range(1, 13)),
        index=today.month - 1,
        format_func=lambda x: calendar.month_name[x]
    )

month_calendar = calendar.monthcalendar(
    selected_year,
    selected_month
)

birthday_map = {}

for person in birthdays:
    dob = date.fromisoformat(person["dob"])

    if dob.month == selected_month:
        birthday_map.setdefault(dob.day, []).append(person["name"])

st.subheader(
    f"{calendar.month_name[selected_month]} {selected_year}"
)

headers = ["Monday", "Tuesday", "Wednesday", "Thursday",
           "Friday", "Saturday", "Sunday"]

columns = st.columns(7)

for col, header in zip(columns, headers):
    col.markdown(f"**{header[:3]}**")

for week in month_calendar:
    columns = st.columns(7)

    for col, day in zip(columns, week):
        with col:
            if day == 0:
                st.write(" ")
            else:
                is_today = (
                    day == today.day
                    and selected_month == today.month
                    and selected_year == today.year
                )

                if day in birthday_map:
                    st.success(
                        f"{'📍 ' if is_today else '🎂 '}{day}"
                    )

                    for name in birthday_map[day]:
                        st.caption(name)
                elif is_today:
                    st.info(f"Today: {day}")
                else:
                    st.write(f"**{day}**")

st.divider()

st.subheader("🎉 This Month's Birthdays")

monthly_birthdays = []

for person in birthdays:
    dob = date.fromisoformat(person["dob"])

    if dob.month == selected_month:
        monthly_birthdays.append({
            "Name": person["name"],
            "Birthday": dob.strftime("%d %B"),
            "Relationship": person["relationship"] or "-"
        })

if monthly_birthdays:
    st.dataframe(
        monthly_birthdays,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No birthdays recorded for this month yet.")