
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path
from datetime import datetime
from database import get_all_birthdays

st.set_page_config(
    page_title="Export & Backup | Birthday Buddy",
    page_icon="💾",
    layout="wide"
)

st.title("💾 Export & Backup")
st.caption("Keep your birthday records portable and safe.")

st.divider()

birthdays = get_all_birthdays()

if birthdays:
    df = pd.DataFrame(birthdays)

    # CSV Export
    st.subheader("📄 Export Birthday Records")
    st.write("Download all your birthday records as a CSV file.")

    csv_data = df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="⬇️ Download Birthday Records (CSV)",
        data=csv_data,
        file_name=f"birthday_records_{datetime.now():%Y%m%d}.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(f"Records ready for export: {len(df)}")

else:
    st.info("No birthday records available to export yet.")

st.divider()

# Database Backup
st.subheader("🗄️ Database Backup")
st.write(
    "Download a complete copy of your SQLite database. "
    "This backup preserves your stored birthday records."
)

database_path = Path("data/birthdays.db")

if database_path.exists():
    backup_name = f"birthday_buddy_backup_{datetime.now():%Y%m%d_%H%M%S}.db"

    with open(database_path, "rb") as database_file:
        backup_data = database_file.read()

    st.download_button(
        label="⬇️ Download Database Backup",
        data=backup_data,
        file_name=backup_name,
        mime="application/octet-stream",
        use_container_width=True
    )

    st.success("Your birthday database is available for backup.")

else:
    st.error("Database file not found. Please check the data folder.")

st.divider()

st.subheader("📌 Backup Tips")
st.markdown("""
- Keep a copy of your CSV file for easy viewing in Excel.
- Store database backups in a safe folder.
- Make a fresh backup whenever you add or update important records.
- Never share your database backup publicly; it may contain personal information.
""")
