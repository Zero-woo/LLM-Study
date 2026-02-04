import openai
import os

from dotenv import load_dotenv

import fastapi
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import uvicorn

from langchain_classic.chains import LLMChain
from langchain_openai.chat_models import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from enums import PromptTemplate

load_dotenv()

app = fastapi.FastAPI(debug=True)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


openai.api_key = os.getenv("OPENAI_API_KEY")

class ChatInput(BaseModel):
    message: str
    # model: str = "gpt-4o-mini"
    # max_tokens:int = 100
    # temperature:float = 0.9


ChatOpenAI = ChatOpenAI(temperature=0.9, max_completion_tokens=250, model="gpt-4o-mini")


def get_llm_chains(llm, template, output_key):
    return LLMChain(
        llm = llm, 
        prompt = ChatPromptTemplate.from_template(template),
        output_key = output_key,
        verbose = True,
    )

message_chain = get_llm_chains(
    ChatOpenAI,
    PromptTemplate.MESSAGE_PROMPT,
    "output"
)





@app.post("/chat")
def chat(input: ChatInput) -> str:
    request = input.model_dump() # {"message": "Hello"}
    response = message_chain(request)["output"]

    # response = openai.chat.completions.create(
    #     model=input.model,
    #     messages=[
    #         {"role":"system", "content":"You are a helpful assistant."},
    #         {"role":"user", "content":input.message},
    #     ],
    #     max_tokens=input.max_tokens,
    #     temperature=input.temperature,
    # )

    return response

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

