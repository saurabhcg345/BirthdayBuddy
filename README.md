\# 🎂 Birthday Buddy



\*\*Never forget a birthday again!\*\*



Birthday Buddy is a simple, locally running birthday management application built with Python, Streamlit, SQLite, Pandas and Plotly.



It helps you store birthday details, track upcoming birthdays, prepare wishes and analyse birthday data — all in one place.



\## ✨ Features



\- 📊 \*\*Dashboard:\*\* Birthday statistics, KPIs and birthday alerts.

\- ➕ \*\*Add Birthdays:\*\* Save names, dates of birth, relationships and notes.

\- 🔍 \*\*Search \& Manage:\*\* Search, edit and delete birthday records.

\- 📅 \*\*Birthday Calendar:\*\* View birthdays month by month.

\- 🎉 \*\*Birthday Wishes:\*\* Generate wishes in different writing styles.

\- 📈 \*\*Analytics:\*\* Visualise birthday distributions and relationships.

\- 📥 \*\*Export:\*\* Download birthday records as CSV.

\- 💾 \*\*Backup:\*\* Download a copy of the SQLite database.



\## 🛠️ Technology Stack



\- Python 3.11

\- Streamlit

\- SQLite

\- Pandas

\- Plotly



\## 📁 Project Structure



```text

BirthdayBuddy/

│

├── app.py

├── database.py

├── utils.py

├── requirements.txt

├── .gitignore

│

├── pages/

│   ├── 1\_Birthday\_Calendar.py

│   ├── 2\_Birthday\_Wishes.py

│   └── 3\_Export\_Backup.py

│

├── assets/

└── data/

&#x20;   └── birthdays.db

```



\## 🚀 Run Locally



\### 1. Clone the repository



```bash

git clone https://github.com/saurabhcg345/BirthdayBuddy.git

cd BirthdayBuddy

```



\### 2. Create and activate the environment



```bash

conda create -n birthday\_buddy python=3.11 -y

conda activate birthday\_buddy

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Launch the application



```bash

streamlit run app.py

```



\## 🔒 Data Privacy



Birthday records are stored locally in an SQLite database. The database and local exports are excluded from Git tracking to help protect personal information.



\## 🎯 Project Goal



Build a simple, free and practical application that makes remembering birthdays effortless.



\---



\*\*Built with ❤️ using Python and Streamlit.\*\*

