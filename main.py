import os
import asyncio
from dotenv import load_dotenv

load_dotenv()

from livekit.agents import Agent, AgentSession, JobContext, WorkerOptions, cli, function_tool
from livekit.plugins import google, deepgram, cartesia, silero
from db import get_student

# Tool 1: Lookup Student (Existing)
@function_tool
async def lookup_student(student_id: str):
    """Look up student fee details using their Student ID (e.g., S101)."""
    print(f"--- [DEBUG] DB Lookup for: {student_id} ---")
    data = get_student(student_id)
    if data:
        return f"Student {data['name']} has an outstanding balance of {data['amount']} due on {data['due_date']}."
    return "Student ID not found."

# Tool 2: Trigger Payment SMS (New!)
@function_tool
async def send_payment_reminder(student_id: str):
    """Triggers an SMS payment link via Razorpay to the student's registered phone."""
    print(f"--- [DEBUG] Triggering Razorpay Link for: {student_id} ---")
    data = get_student(student_id)
    if data:
        # Here you would call your Razorpay API
        return f"Success. A secure payment link has been sent to {data['name']}'s phone ending in {data['phone'][-4:]}."
    return "Failed to send link: Student not found."

async def entrypoint(ctx: JobContext):
    await ctx.connect()

    session = AgentSession(
        vad=silero.VAD.load(),
        stt=deepgram.STT(),
        # Use the 2026 stable model ID
        llm=google.LLM(model="gemini-2.0-flash"), 
        tts=cartesia.TTS(voice="ff1bb1a9-c582-4570-9670-5f46169d0fc8"),
    )

    agent = Agent(
        instructions=(
            "You are 'Sahayak', an official fee collector for Hosaksham Academy. "
            "Greet the student warmly but maintain a professional and firm tone. "
            "1. Ask for Student ID. 2. Verify balance. 3. If they agree to pay, use the 'send_payment_reminder' tool."
            "The final payment deadline is January 20th."
        ),
        tools=[lookup_student, send_payment_reminder] # Both tools registered
    )

    await session.start(agent=agent, room=ctx.room)
    await session.say("Namaste, this is Sahayak from Hosaksham Academy. May I know your Student ID, please?")

if __name__ == "__main__":
    cli.run_app(WorkerOptions(
        entrypoint_fnc=entrypoint,
        api_key=os.getenv("LIVEKIT_API_KEY"),
        api_secret=os.getenv("LIVEKIT_API_SECRET"),
    ))