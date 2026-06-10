
from openai import OpenAI
from src.config import *
client=OpenAI(base_url=VLLM_BASE_URL,api_key='EMPTY')
def generate(prompt):
    r=client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{'role':'system','content':'Manufacturing assistant'},
                  {'role':'user','content':prompt}],
        temperature=0.2)
    return r.choices[0].message.content
