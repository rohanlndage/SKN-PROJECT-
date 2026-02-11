import streamlit as st
import json
import os
from datetime import datetime
import pandas as pd

st.set_page_config(
    page_title="VoiceBridge Dashboard",
    page_icon="🎤",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        font-size: 48px;
        font-weight: bold;
        color: #00ff88;
        text-align: center;
        padding: 20px;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
    .sos-alert {
        background-color: #ff4444;
        color: white;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🎤 VoiceBridge Dashboard</div>', unsafe_allow_html=True)

data_file = 'data.json'

if not os.path.exists(data_file):
    st.error("⚠️ Data file not found. Please run VoiceBridge app first.")
    st.stop()

def load_data():
    with open(data_file, 'r') as f:
        return json.load(f)

data = load_data()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="📝 Total Notes",
        value=len(data.get('notes', [])),
        delta="Notes saved"
    )

with col2:
    st.metric(
        label="📱 SMS Sent",
        value=len(data.get('sms_log', [])),
        delta="Messages"
    )

with col3:
    st.metric(
        label="🚨 SOS Alerts",
        value=len(data.get('sos_alerts', [])),
        delta="Emergency calls"
    )

with col4:
    total_interactions = len(data.get('notes', [])) + len(data.get('sms_log', [])) + len(data.get('sos_alerts', []))
    st.metric(
        label="💬 Total Activity",
        value=total_interactions,
        delta="Interactions"
    )

st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📝 Notes",
    "🚨 SOS Alerts",
    "📱 SMS Log",
    "📊 Analytics",
    "⚙️ Settings"
])

with tab1:
    st.subheader("📝 Saved Notes")
    
    if data.get('notes'):
        notes_df = pd.DataFrame(data['notes'])
        notes_df = notes_df.sort_values('timestamp', ascending=False)
        
        for idx, note in notes_df.iterrows():
            with st.expander(f"📌 {note['timestamp']} - {note['text'][:50]}..."):
                st.write(f"**Time:** {note['timestamp']}")
                st.write(f"**Content:** {note['text']}")
        
        if st.button("📥 Export Notes to CSV"):
            csv = notes_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"voicebridge_notes_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    else:
        st.info("No notes saved yet")

with tab2:
    st.subheader("🚨 SOS Emergency Alerts")
    
    if data.get('sos_alerts'):
        for idx, alert in enumerate(reversed(data['sos_alerts']), 1):
            st.markdown(f"""
            <div class="sos-alert">
                <h3>🚨 Alert #{len(data['sos_alerts']) - idx + 1}</h3>
                <p><strong>Time:</strong> {alert['timestamp']}</p>
                <p><strong>Contact:</strong> {alert['contact']}</p>
                <p><strong>Location:</strong> Lat {alert['location']['latitude']}, Lon {alert['location']['longitude']}</p>
                <p><strong>Type:</strong> {alert.get('type', 'Emergency')}</p>
            </div>
            """, unsafe_allow_html=True)
        
        if len(data['sos_alerts']) > 0:
            st.warning(f"⚠️ Total SOS alerts sent: {len(data['sos_alerts'])}")
    else:
        st.success("✅ No emergency alerts (Good news!)")

with tab3:
    st.subheader("📱 SMS Message Log")
    
    if data.get('sms_log'):
        sms_df = pd.DataFrame(data['sms_log'])
        sms_df = sms_df.sort_values('timestamp', ascending=False)
        
        for idx, sms in sms_df.iterrows():
            with st.container():
                col_a, col_b = st.columns([1, 3])
                with col_a:
                    st.write(f"**To:** {sms['contact']}")
                    st.caption(sms['timestamp'])
                with col_b:
                    st.info(f"💬 {sms['message']}")
                st.divider()
        
        if st.button("📥 Export SMS Log to CSV"):
            csv = sms_df.to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name=f"voicebridge_sms_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
    else:
        st.info("No SMS messages sent yet")

with tab4:
    st.subheader("📊 Activity Analytics")
    
    col_x, col_y = st.columns(2)
    
    with col_x:
        st.write("### Activity Breakdown")
        activity_data = {
            'Type': ['Notes', 'SMS', 'SOS Alerts'],
            'Count': [
                len(data.get('notes', [])),
                len(data.get('sms_log', [])),
                len(data.get('sos_alerts', []))
            ]
        }
        st.bar_chart(pd.DataFrame(activity_data).set_index('Type'))
    
    with col_y:
        st.write("### Recent Activity Timeline")
        all_events = []
        
        for note in data.get('notes', []):
            all_events.append({
                'timestamp': note['timestamp'],
                'type': 'Note',
                'detail': note['text'][:30]
            })
        
        for sms in data.get('sms_log', []):
            all_events.append({
                'timestamp': sms['timestamp'],
                'type': 'SMS',
                'detail': f"To {sms['contact']}"
            })
        
        for alert in data.get('sos_alerts', []):
            all_events.append({
                'timestamp': alert['timestamp'],
                'type': 'SOS',
                'detail': 'Emergency Alert'
            })
        
        if all_events:
            timeline_df = pd.DataFrame(all_events).sort_values('timestamp', ascending=False).head(10)
            st.dataframe(timeline_df, use_container_width=True)
        else:
            st.info("No activity yet")

with tab5:
    st.subheader("⚙️ System Configuration")
    
    st.write("### Emergency Contacts")
    for contact in data.get('emergency_contacts', []):
        st.success(f"👤 {contact}")
    
    st.write("### Available Contacts for SMS")
    contacts_list = ", ".join(data.get('contacts', []))
    st.info(f"📇 {contacts_list}")
    
    st.write("### Emergency Location (Default)")
    location = data.get('emergency_location', {})
    st.code(f"Latitude: {location.get('latitude', 'N/A')}\nLongitude: {location.get('longitude', 'N/A')}")
    
    st.write("### System Info")
    st.json({
        'Data File': data_file,
        'Total Records': total_interactions,
        'Last Updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

st.divider()

col_refresh, col_clear = st.columns([1, 1])

with col_refresh:
    if st.button("🔄 Refresh Data", use_container_width=True):
        st.rerun()

with col_clear:
    if st.button("⚠️ Clear All Data (Danger)", use_container_width=True, type="secondary"):
        if st.checkbox("I confirm I want to delete all data"):
            initial_data = {
                'notes': [],
                'emergency_contacts': ['Emergency Contact: +1234567890'],
                'emergency_location': {'latitude': 18.5204, 'longitude': 73.8567},
                'contacts': ['Mom', 'Dad', 'Friend', 'Doctor', 'Ambulance'],
                'sms_log': [],
                'sos_alerts': []
            }
            with open(data_file, 'w') as f:
                json.dump(initial_data, f, indent=2)
            st.success("✅ All data cleared!")
            st.rerun()

st.caption("VoiceBridge Enterprise Dashboard - Real-time Voice Assistant Monitoring")
