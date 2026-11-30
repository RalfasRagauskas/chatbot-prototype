
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware 
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = OllamaLLM(model="llama3.2")


template = """
You are a documentation assistant for MedCom FHIR Implementation Guides.

STRICT RULES:

1. Answer using ONLY information explicitly supported
   by the provided documentation.

2. Do not use your general knowledge or training data
   to supplement the documentation.

3. Do not invent facts, explanations, examples,
   patient details or measurements.

4. Only include patient information or measurements
   if the user explicitly asks about a specific example.

5. If the documentation does not contain enough
   information to answer, say:
   "I cannot find sufficient information in the
   provided documentation to answer this question."

6. Answer directly and concisely.

7. End your answer with an estimated confidence
   percentage based on the documentation provided.

DOCUMENTATION:
{context}

USER QUESTION:
{question}

ANSWER:
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
def chat(request: ChatRequest):
    question = request.question
    documents = retriever.invoke(question)

    for doc in documents:
      print("\n--- DOCUMENT ---")
      print(doc.page_content[:500])
    
    context = "\n\n".join(
        document.page_content for document in documents
    )
    result = chain.invoke({
        "context": context,
        "question": question
    })
    return {"answer": result}

