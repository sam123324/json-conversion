from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
# from app.models.claim_schema import ClaimForm
from app.models.extracted_flat import FlatClaimExtraction




llm = ChatOllama(model="gemma3:27b-cloud", temperature=0)

prompt = ChatPromptTemplate.from_messages([
    ("system",
     """You are an insurance document extraction engine.
Extract ONLY the fields defined in the schema.
Do NOT guess.
Missing values must be null.
Dates: YYYY-MM-DD.
Amounts: numbers only.
Return JSON only."""),
    ("human", "{text}")
])

# structured_llm = llm.with_structured_output(ClaimForm)
structured_llm = llm.with_structured_output(FlatClaimExtraction)


def extract(text: str):
    chain = prompt | structured_llm
    return chain.invoke({"text": text}).model_dump()
