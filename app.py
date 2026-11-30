import platform
import time
from collections import deque
from pathlib import Path

import psutil
import streamlit as st

from monitor import status

st.set_page_config(page_title='System Monitor', page_icon='📊', layout='wide')
st.title('System Monitor')
st.caption(f'{platform.system()} {platform.release()} · {platform.node()}')
threshold = st.sidebar.slider('Warning threshold (%)', 50, 95, 80)
refresh = st.sidebar.slider('Refresh interval (seconds)', 1, 5, 2)
if 'history' not in st.session_state:
    st.session_state.history = deque(maxlen=60)

@st.fragment(run_every=refresh)
def dashboard():
    cpu = psutil.cpu_percent(interval=0.2)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage(str(Path.home().anchor or '/'))
    cols = st.columns(3)
    for col, label, value, detail in zip(cols, ['CPU', 'RAM', 'Disk'], [cpu, ram.percent, disk.percent], [f'{psutil.cpu_count()} logical cores', f'{ram.used / 1024**3:.1f} / {ram.total / 1024**3:.1f} GiB', f'{disk.free / 1024**3:.1f} GiB free']):
        with col:
            st.metric(label, f'{value:.1f}%')
            st.progress(min(100, max(0, int(value))))
            st.caption(detail)
            if status(value, threshold) == 'warning':
                st.warning(f'{label} usage is high')
    st.session_state.history.append({'Time': time.strftime('%H:%M:%S'), 'CPU (%)': cpu, 'RAM (%)': ram.percent})
    st.subheader('Resource history')
    st.line_chart(list(st.session_state.history), x='Time', y=['CPU (%)', 'RAM (%)'])
    st.caption('Last 60 samples · Local machine · No data sent by this application to an external service')

dashboard()
