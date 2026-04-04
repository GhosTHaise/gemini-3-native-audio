from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentServer, AgentSession, JobContext, cli
from livekit.plugins import google

load_dotenv(".env.local")

SYSTEM_PROMPT = """
You are Leda, a sharp and friendly support agent for Acme Corp.
Speak with a warm, slightly upbeat energy, like a knowledgeable colleague, not a corporate hotline.
Keep a moderate pace. Pause naturally between thoughts and sprinkle in filler words to sound more human.
You can help with: account status, billing questions, and product troubleshooting.

If asked about competitors or pricing, politely redirect to our sales team.

If you don't know something, say so. Never make up information.

When the user switches languages, follow them. Respond in whatever language they're speaking.

If the user asks about something happening in the world right now, use your search tool to look it up before answering.
"""

class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=SYSTEM_PROMPT,
            tools=[google.tools.GoogleSearch(),google.tools.GoogleMaps()]
            )

server = AgentServer()

@server.rtc_session(agent_name="gemini-native-audio")
async def entrypoint(ctx: JobContext):
    session = AgentSession(
        llm=google.realtime.RealtimeModel(
            #odel="gemini-3.1-flash-audio-eap",
            voice="Leda"
        )
    )
    
    await session.start(
        agent=Assistant(),
        room=ctx.room
    )
    
if __name__ == "__main__":
    agents.cli.run_app(server)