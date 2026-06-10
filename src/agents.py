
from src.vector_store import search
from src.llm_client import generate
from src.guardrails import confidence
from src.ticketing import create_ticket
from src.config import VECTOR_DB_PATH

def run_agent(machine,issue):
    ctx=search(issue,VECTOR_DB_PATH,3)
    conf=confidence(ctx)
    prompt=f'''
Machine:{machine}
Issue:{issue}
Context:{ctx}
Give likely cause, actions, citations.
'''
    ans=generate(prompt)
    ticket=create_ticket(machine,issue) if conf=='LOW' else None
    return {'answer':ans,'confidence':conf,'sources':ctx,'ticket':ticket}
