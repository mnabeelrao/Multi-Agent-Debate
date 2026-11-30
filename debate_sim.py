import os
import json
from crewai import Agent, Task, Crew, Process, LLM
from pydantic import BaseModel, Field
from duckduckgo_search import DDGS

# ==========================================
# 0. Environment Setup
# ==========================================
# Prevents CrewAI from looking for an OpenAI key on startup
os.environ["OPENAI_API_KEY"] = "NA"

# ==========================================
# 1. Define Output Structure
# ==========================================
class DebateSummary(BaseModel):
    topic: str = Field(description="The core topic or question being debated.")
    pro_perspective: str = Field(description="Summary of the arguments in favor or positive aspects.")
    con_perspective: str = Field(description="Summary of the arguments against or negative concerns.")
    moderator_verdict: str = Field(description="The balanced, neutral synthesis and final conclusion.")
    consensus_score: int = Field(description="How close the two sides are to an agreement, from 1 to 10.")

def run_terminal_debate():
    print("\n" + "="*50)
    print("🗣️  UNIVERSAL TERMINAL DEBATE ENGINE")
    print("="*50)
    
    # Take input right in the terminal
    user_topic = input("\nEnter the debate topic or question: ")
    if not user_topic.strip():
        user_topic = "Is the shift toward decentralized edge computing actually happening or just hype?"

    # --- STEP 1: Live Web Search ---
    print("\n🔍 Scanning the live web via DuckDuckGo for recent updates...")
    web_context = ""
    try:
        with DDGS() as ddgs:
            search_results = list(ddgs.text(user_topic, max_results=3))
            if search_results:
                context_pieces = [f"- {res['body']}" for res in search_results]
                web_context = "\n".join(context_pieces)
                print("✅ Web context retrieved successfully!")
    except Exception as e:
        web_context = "Could not fetch live data. Relying on baseline knowledge."
        print("⚠️ Web search restricted. Defaulting to local model baseline.")

    # --- STEP 2: Initializing Agents ---
    print("🤖 Booting up local AI Agents using gemma2:2b...")
    
    local_llm = LLM(
        model="ollama/gemma2:2b",  # Points to your fresh local model
        base_url="http://localhost:11434"
    )

    optimist_agent = Agent(
        role='Forward-Thinking Optimist',
        goal='Highlight the benefits, positive outcomes, innovations, and progress of the topic.',
        backstory='You are an enthusiastic futurist. You use real-world facts to defend development and positive trends.',
        verbose=False, allow_delegation=False, llm=local_llm
    )

    skeptic_agent = Agent(
        role='Critical Skeptic',
        goal='Identify flaws, hidden risks, ethical breakdowns, and controversies surrounding the topic.',
        backstory='You are a sharp critic. You look beneath surface hype, pinpointing real dangers or drawbacks.',
        verbose=False, allow_delegation=False, llm=local_llm
    )

    moderator_agent = Agent(
        role='Objective Moderator',
        goal='Synthesize the opposing views into a fair, logical, and deeply objective final assessment.',
        backstory='You are an elite research analyst. You sift through both arguments and present the unvarnished reality.',
        verbose=False, allow_delegation=False, llm=local_llm
    )

    # --- STEP 3: Defining Tasks ---
    task_1 = Task(
        description=f'Provide a strong, fact-backed argument FOR: "{user_topic}".\n\nContext:\n{web_context}', 
        expected_output='An optimistic perspective essay.', agent=optimist_agent
    )
    task_2 = Task(
        description=f'Provide a strong, fact-backed argument AGAINST: "{user_topic}". Counter the Optimist.\n\nContext:\n{web_context}', 
        expected_output='A critical, skeptical perspective essay.', agent=skeptic_agent
    )
    task_3 = Task(
        description=f'Review the debate regarding: "{user_topic}". Compile the final structured JSON summary.', 
        expected_output='JSON summary parsing the arguments.', agent=moderator_agent, output_json=DebateSummary
    )

    # --- STEP 4: Assembling Crew and Executing ---
    print("🎙️  Debate in progress... The agents are collaborating (this takes a moment)...")
    
    debate_crew = Crew(
        agents=[optimist_agent, skeptic_agent, moderator_agent],
        tasks=[task_1, task_2, task_3],
        process=Process.sequential, verbose=False
    )

    result = debate_crew.kickoff()

    # --- STEP 5: Print Results to Terminal ---
    print("\n" + "="*50)
    print("💥 DEBATE CONCLUDED SUCCESSFULLY!")
    print("="*50)

    try:
        parsed = json.loads(result.raw)
        
        print(f"\n👍 THE OPTIMIST'S CASE:\n{parsed['pro_perspective']}")
        print(f"\n👎 THE SKEPTIC'S CASE:\n{parsed['con_perspective']}")
        print(f"\n⚖️  MODERATOR'S FINAL VERDICT:\n{parsed['moderator_verdict']}")
        print(f"\n📊 CONSENSUS SCORE: {parsed['consensus_score']} / 10")
        
    except json.JSONDecodeError:
        print("\n⚠️ Failed to output JSON format. Raw output stream below:")
        print(result.raw)

if __name__ == "__main__":
    run_terminal_debate()

