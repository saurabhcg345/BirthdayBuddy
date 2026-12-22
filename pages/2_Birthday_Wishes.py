
import streamlit as st
from datetime import date
from database import get_all_birthdays
from utils import get_birthday_details

st.set_page_config(
    page_title="Birthday Wishes",
    page_icon="💌",
    layout="wide"
)

st.title("💌 Birthday Wishes Generator")
st.caption("Never struggle to find the right words again!")

birthdays = get_all_birthdays()

if not birthdays:
    st.info("Add some birthdays first to generate personalised wishes.")
    st.stop()

people = {
    f"{p['name']} (ID: {p['id']})": p
    for p in birthdays
}

selected_label = st.selectbox(
    "Choose someone special",
    list(people.keys())
)

person = people[selected_label]

name = person["name"]
relationship = person["relationship"] or "Friend"

details = get_birthday_details(person["dob"])

age = details["age"]

st.divider()

st.subheader(f"🎂 Wishes for {name}")

style = st.selectbox(
    "Choose message style",
    [
        "Heartfelt",
        "Funny",
        "Simple & Sweet",
        "Professional"
    ]
)

if style == "Heartfelt":
    message = (
        f"Happy Birthday, {name}! ❤️\n\n"
        "Wishing you endless happiness, good health, "
        "success and beautiful memories. May this new "
        "chapter of your life bring you everything "
        "you have been dreaming of. Have an amazing day!"
    )

elif style == "Funny":
    message = (
        f"Happy Birthday, {name}! 😂🎂\n\n"
        f"Congratulations on turning {age}! "
        "You're not getting older, you're just becoming "
        "a classic. Have lots of cake, enjoy your day "
        "and remember that calories don't count on birthdays!"
    )

elif style == "Professional":
    message = (
        f"Dear {name},\n\n"
        "Wishing you a very Happy Birthday! "
        "May the year ahead bring you continued success, "
        "happiness and good health. Have a wonderful celebration!"
    )

else:
    message = (
        f"Happy Birthday, {name}! 🎉\n\n"
        "Wishing you a fantastic day filled with smiles, "
        "love and happiness. Have a wonderful year ahead!"
    )

st.markdown("### Your Birthday Message")

edited_message = st.text_area(
    "Edit your message",
    value=message,
    height=220
)

st.download_button(
    label="📥 Download Birthday Wish",
    data=edited_message,
    file_name=f"birthday_wish_{name.replace(' ', '_')}.txt",
    mime="text/plain",
    use_container_width=True
)

st.caption(
    f"Relationship: {relationship} | "
    f"Turning: {age}"
)
