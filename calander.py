
import streamlit as st
import calendar
from datetime import date

st.set_page_config(
    page_title="Colorful Calendar 2027",
    page_icon="📅",
    layout="wide"
)

st.title("🌈 Colorful Calendar 2027")
st.subheader("Explore all 12 months of 2027")

calendar.setfirstweekday(calendar.SUNDAY)

colors = [
    "#FF6B6B", "#FF9F43", "#F7B731",
    "#20BF6B", "#0FB9B1", "#45AAF2",
    "#4B7BEC", "#A55EEA", "#D980FA",
    "#FC5C65", "#778CA3", "#2D98DA"
]

today = date.today()

st.markdown("""
<style>
.month-card {
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 20px;
    background: white;
    box-shadow: 0 4px 12px rgba(0,0,0,0.12);
    color: #222;
}
.month-title {
    text-align: center;
    color: white;
    padding: 10px;
    border-radius: 10px;
    font-size: 23px;
    font-weight: bold;
}
table {
    width: 100%;
    text-align: center;
    border-collapse: collapse;
}
th {
    padding: 8px 2px;
    color: #555;
}
td {
    padding: 8px 2px;
    border-radius: 6px;
}
</style>
""", unsafe_allow_html=True)

months = list(calendar.month_name)[1:]

cols = st.columns(3)

for month in range(1, 13):

    color = colors[month - 1]
    month_name = months[month - 1]

    weeks = calendar.monthcalendar(2027, month)

    html = f"""
    <div class="month-card">
        <div class="month-title"
             style="background:{color}">
            {month_name} 2027
        </div>
        <table>
            <tr>
                <th>Sun</th>
                <th>Mon</th>
                <th>Tue</th>
                <th>Wed</th>
                <th>Thu</th>
                <th>Fri</th>
                <th>Sat</th>
            </tr>
    """

    for week in weeks:
        html += "<tr>"

        for day_index, day in enumerate(week):

            if day == 0:
                html += "<td></td>"
            else:
                bg = "#f1f2f6"
                text_color = "#333"

                # Highlight weekends
                if day_index in [0, 6]:
                    bg = "#ffeaa7"

                # Highlight today's date
                if today == date(2027, month, day):
                    bg = color
                    text_color = "white"

                html += f"""
                <td style="
                    background:{bg};
                    color:{text_color};
                    font-weight:bold;
                ">{day}</td>
                """

        html += "</tr>"

    html += """
        </table>
    </div>
    """

    with cols[(month - 1) % 3]:
        st.markdown(
            html,
            unsafe_allow_html=True
        )

st.markdown("---")

st.markdown("""
<h3 style='text-align:center;'>
✨ Happy New Year 2027! ✨
</h3>
""", unsafe_allow_html=True)


