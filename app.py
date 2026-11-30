import streamlit as st
from groq import Groq
import os


st.set_page_config(page_title="AI Debate Crew", page_icon="⚖️", layout="wide")
st.title("⚖️ Multi-Agent Debate Arena")
st.write("Watch AI agents debate hot topics natively using Groq models.")


st.sidebar.title("Configuration")
api_key_input = st.sidebar.text_input(
    "Enter Groq API Key:", 
    value=os.environ.get("GROQ_API_KEY", ""), 
    type="password"
)


topic = st.text_input("Enter a debate topic:", value="Is artificial general intelligence a threat to humanity?")

if st.button("Start Debate"):
    if not api_key_input:
        st.error("Please enter your Groq API Key in the sidebar to proceed.")
    elif not topic.strip():
        st.error("Please enter a valid topic.")
    else:
        with st.status("🎙️ Debate Arena Active... Initializing Agents...", expanded=True) as status:
            try:
                
                client = Groq(api_key=api_key_input)
                model_name = "llama-3.3-70b-versatile"

                
                status.update(label="🎙️ Proponent Debater is formulating an opening argument...", state="running")
                
                pro_system_prompt = (
                    "You are an elite Proponent Debater known for sharp rhetoric, structural logic, and compelling evidence. "
                    f"Your job is to argue passionately and factually IN FAVOR of the stance: '{topic}'."
                )
                pro_task_description = f"Formulate a powerful 3-paragraph opening argument supporting the stance: '{topic}'. Focus on rapid scaling laws, existential alignment risks, and macroeconomic impacts."
                
                pro_response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": pro_system_prompt},
                        {"role": "user", "content": pro_task_description}
                    ],
                    temperature=0.7
                )
                pro_output = pro_response.choices[0].message.content
                
                st.markdown("### 🟢 Proponent Debater Opening Statement")
                st.markdown(pro_output)
                st.write("---")

                # ---------------------------------------------------------
                # --- AGENT 2: Opponent Debater ---
                # ---------------------------------------------------------
                status.update(label="🎙️ Opponent Debater is analyzing and preparing a rebuttal...", state="running")
                
                con_system_prompt = (
                    "You excel at finding flaws in arguments, introducing counter-evidence, and defending the status quo. "
                    f"Your job is to argue passionately and factually AGAINST the stance: '{topic}'."
                )
                con_task_description = (
                    f"Review the topic '{topic}' and this opening statement from your opponent:\n\n"
                    f"\"{pro_output}\"\n\n"
                    "Compile a devastating 3-paragraph rebuttal attacking common assumptions on the pro side. "
                    "Focus on hardware limitations, current technological roadblocks, and historical false-alarm panics."
                )
                
                con_response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": con_system_prompt},
                        {"role": "user", "content": con_task_description}
                    ],
                    temperature=0.7
                )
                con_output = con_response.choices[0].message.content
                
                st.markdown("### 🔴 Opponent Debater Rebuttal")
                st.markdown(con_output)
                st.write("---")

                # ---------------------------------------------------------
                # --- AGENT 3: Debate Judge ---
                # ---------------------------------------------------------
                status.update(label="⚖️ Judge is reviewing arguments and preparing a final verdict...", state="running")
                
                judge_system_prompt = (
                    "You are a seasoned constitutional judge who values facts, despises logical fallacies, "
                    "and delivers strictly neutral, objective verdicts."
                )
                judge_task_description = (
                    f"Review the debate on the topic: '{topic}'.\n\n"
                    f"PRO SIDE OPENING:\n{pro_output}\n\n"
                    f"CON SIDE REBUTTAL:\n{con_output}\n\n"
                    "Evaluate the strength, factual alignment, and structural logic of both positions. "
                    "Provide a comprehensive final verdict detailing who won, why they won, and a summary breakdown of both sides."
                )
                
                judge_response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": judge_system_prompt},
                        {"role": "user", "content": judge_task_description}
                    ],
                    temperature=0.3  # Lower temperature for objective judgment
                )
                judge_output = judge_response.choices[0].message.content
                
                status.update(label="💥 Debate Concluded Successfully!", state="complete")
                
                # --- FINAL DISPLAY ---
                st.subheader("🏁 Final Verdict & Analysis")
                st.markdown(judge_output)
                
            except Exception as e:
                status.update(label="❌ Execution Failed", state="error")
                st.error(f"An error occurred: {e}")