from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()  
 
llm = ChatGroq(
    model="meta-llama/llama-4-maverick-17b-128e-instruct",
    temperature=0
)
