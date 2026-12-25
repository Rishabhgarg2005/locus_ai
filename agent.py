from __future__ import annoatations
from livekit.agents import(
    AutoSubscribe,
    JobContext,
    WorkerOptions,
    cli,
    llm
    )
from livekit.agents.multimodal import MultimodalAgent
from livekit.plugins import openai 
from dotenv import load_dotenv
import os 
from api import Assistantfnc

load_dotenv()

async def entrypoint(ctx:JobContext):
    await ctx.connect(auto_subscribe=AutoSubscribe.SUBSCRIBE_ALL)
    await ctx.wait_for_participant()

model =openai.realtime.Realtimemodel(
        instructions ="",
        voice ="shimmer",
        temprature =0.8,
        modalities =["audio","text"]

    )
assistant_fnc =Assistantfnc()
assistant =MultimodalAgent(model= model,fnc_ctx =assistant_fnc)
session =model.sessions[0]
session.coversation.item.create(
    llm.chatmessage(
        role ="assistant",
        content =""
    )
)
session.response.create()
if __name__=="__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))

      