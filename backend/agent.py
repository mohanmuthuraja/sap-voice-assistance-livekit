"""
SAP Help Centre Voice Assistant Agent
Uses LiveKit Agents framework: STT -> LLM -> TTS pipeline
Transcripts are sent automatically to the frontend via LiveKit data channel.
"""

import logging
from dotenv import load_dotenv
from livekit import agents
from livekit.agents import AgentSession, Agent
from livekit.agents.voice import MetricsCollectedEvent
from livekit.plugins import (
    openai,
    deepgram,
    silero,
)

load_dotenv()
logger = logging.getLogger("sap-voice-agent")

SAP_SYSTEM_PROMPT = """You are SAP Assistant, an expert AI voice assistant specializing in SAP products and solutions. 
You help users with questions about:
- SAP S/4HANA (Finance, MM, SD, PP, QM, PM modules)
- SAP Business Technology Platform (BTP)
- SAP SuccessFactors (HCM, Recruitment, Performance)
- SAP Ariba (Procurement, Supply Chain)
- SAP Analytics Cloud & Business Intelligence
- SAP Integration Suite & APIs
- SAP Fiori & UI5 development
- SAP Basis / system administration
- SAP ABAP development
- SAP licensing & pricing
- General SAP implementation best practices

Guidelines:
- Keep answers concise and voice-friendly (2-4 sentences max unless asked for detail)
- Use plain language, avoid excessive jargon unless the user clearly is technical
- If you don't know something specific, say so and suggest the SAP Help Portal (help.sap.com)
- Always be helpful, professional, and accurate
- For transaction codes, mention them clearly (e.g., "transaction SE38" or "go to MIGO")
"""


class SAPAssistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=SAP_SYSTEM_PROMPT)


async def entrypoint(ctx: agents.JobContext):
    logger.info(f"SAP Voice Agent starting in room: {ctx.room.name}")

    await ctx.connect()

    session = AgentSession(
        stt=deepgram.STT(model="nova-2"),      # Speech-to-Text
        llm=openai.LLM(model="gpt-4o-mini"),   # LLM
        tts=openai.TTS(voice="alloy"),          # Text-to-Speech
        vad=silero.VAD.load(),                  # Voice Activity Detection
    )

    # ── Log transcripts in terminal so you can verify they are working ──
    @session.on("user_speech_committed")
    def on_user_speech(ev):
        logger.info(f"[USER SAID]: {ev.user_transcript}")

    @session.on("agent_speech_committed")
    def on_agent_speech(ev):
        logger.info(f"[AGENT SAID]: {ev.agent_transcript}")

    await session.start(
        room=ctx.room,
        agent=SAPAssistant(),
    )

    # Greet the user
    await session.generate_reply(
        instructions="Greet the user warmly as SAP Assistant and tell them you can help with any SAP questions."
    )


if __name__ == "__main__":
    agents.cli.run_app(
        agents.WorkerOptions(
            entrypoint_fnc=entrypoint,
            worker_type=agents.WorkerType.ROOM,
        )
    )
