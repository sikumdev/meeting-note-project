from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from functools import lru_cache

from app.schemas.minutes import MeetingMinutes

load_dotenv()

@lru_cache
def get_llm() -> ChatOpenAI:
    llm = ChatOpenAI(model='gpt-4o-mini', temperature=0.8)
    return llm

@lru_cache
def get_template() -> ChatPromptTemplate:
    chat_template = ChatPromptTemplate.from_messages([('system',''),('human',{input})])
    return chat_template

@lru_cache
def get_structured_llm() -> ChatOpenAI:
    return get_llm().with_structured_output(MeetingMinutes)
    





