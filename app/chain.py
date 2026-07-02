from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langfuse import get_client,observe
from dotenv import load_dotenv
import os
load_dotenv()
langfuse=get_client()

llm=ChatGroq(api_key=os.getenv('GROQ_API_KEY'),model_name='llama-3.3-70b-versatile')
@observe
def answer(retrieved_chunks:list,query:str)->str:
    context="\n\n".join(r['text'] for r in retrieved_chunks)
        
    prompt=ChatPromptTemplate.from_template("""You are a warm and friendly document intelligence agent read the user query and give out answer within the defined context only, if you do not have the answer say out the same 
            query:{query}
            context:{context}
            Answer:
    """)
    chain=prompt|llm
    response=chain.invoke({"query":query,"context":context}).content
    return response    

