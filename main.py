import streamlit as st
from streamlit_option_menu import option_menu
#st.title("my streamlit apps")
#st.header("My project")
#.subheader("My Titile")
#sidebar
st.sidebar.title("My title")
st.sidebar.header("my words under the title")

with st.sidebar:
    data = option_menu(
        menu_title = "My APPS",
        options = ["dataset","prediction","report"],
        icons = ["1-square-fill","2-square-fill","3-square-fill"]
    )
#ipo side la irukura option ah click panna enna varanumo atha kondu varathu like chatgpt     
if data == "dataset":
    st.title("dataset pages")
elif data == "prediction":
    st.title("prediction")
elif data == "report":
    st.title("report")
    st.write("this is my report page")
#st.metric("python","20","30%")