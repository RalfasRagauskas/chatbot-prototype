
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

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

while True:
    print("\n\n---------------")

    question = input("Ask your question (q to quit): ")

    if question.lower() == "q":
        break

    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content for document in documents
    )

    result = chain.invoke({
        "context": context,
        "question": question
    })

    print("\nAnswer:")
    print(result)
