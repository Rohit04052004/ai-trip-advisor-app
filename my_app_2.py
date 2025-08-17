from TripCrew import guide_expert, location_expert, planner_expert, location_task, guide_task, planner_task
from crewai import Crew, Process
import streamlit as st

st.set_page_config(page_title="AI Trip Planner", page_icon="🌍", layout="wide")

# Streamlit App Title
st.title("🌍 AI-Powered Trip Planner")
st.subheader("Plan your next adventure with the power of AI")

st.info("Please fill in your travel details in the sidebar to the left and click 'Generate Travel Plan' to start.")

st.sidebar.header("Your Travel Details")

# User Inputs in the sidebar
from_city = st.sidebar.text_input("🏡 From City", "India")
destination_city = st.sidebar.text_input("✈️ Destination City", "Rome")

col1, col2 = st.sidebar.columns(2)
with col1:
    date_from = st.date_input("📅 Departure Date")
with col2:
    date_to = st.date_input("📅 Return Date")

interests = st.sidebar.text_area("🎯 Your Interests (e.g., sightseeing, food, adventure)", "sightseeing and good food")

# Button to run CrewAI
if st.sidebar.button("🚀 Generate Travel Plan"):
    if not from_city or not destination_city or not date_from or not date_to or not interests:
        st.error("⚠️ Please fill in all fields before generating your travel plan.")
    else:
        with st.spinner('🤖 AI is crafting your personalized itinerary... This may take a moment!'):
            # Initialize Tasks
            loc_task = location_task(location_expert, from_city, destination_city, date_from, date_to)
            guid_task = guide_task(guide_expert, destination_city, interests, date_from, date_to)
            plan_task = planner_task([loc_task, guid_task], planner_expert, destination_city, interests, date_from, date_to)

            # Define Crew
            crew = Crew(
                agents=[location_expert, guide_expert, planner_expert],
                tasks=[loc_task, guid_task, plan_task],
                process=Process.sequential,
                full_output=True,
                verbose=True,
            )

            # Run Crew AI
            result = crew.kickoff()

        # Display Results
        st.subheader("✅ Here is Your AI-Powered Travel Plan!")
        st.markdown(result)


        # Ensure result is a string
        travel_plan_text = str(result)  # ✅ Convert CrewOutput to string

        st.download_button(
            label="📥 Download Travel Plan",
            data=travel_plan_text,  # ✅ Now passing a valid string
            file_name=f"Travel_Plan_{destination_city}.txt",
            mime="text/plain"
        )
