
import streamlit as st
from src.agents import run_agent

st.set_page_config(layout='wide')
st.title('LineGuard AI - Shopfloor Assistant')

machine=st.text_input('Machine','Hydraulic Press HP-02')
issue=st.text_area('Issue','Alarm E-204')

if st.button('Ask Assistant'):
    r=run_agent(machine,issue)
    st.subheader('Response')
    st.write(r['answer'])
    st.metric('Confidence',r['confidence'])
    st.subheader('Sources')
    st.write(r['sources'])
    if r['ticket']:
        st.error('Escalation Ticket Created')
        st.json(r['ticket'])
