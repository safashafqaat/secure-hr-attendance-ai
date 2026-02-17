from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits.sql.base import create_sql_agent

from connection import engine
from groq_llm import llm
from memory import memory
from prompt import SYSTEM_PROMPT



db = SQLDatabase(engine)

toolkit = SQLDatabaseToolkit(
    db=db,
    llm=llm
)

agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    prefix=SYSTEM_PROMPT,
    memory=memory,
    verbose=True,
    handle_parsing_errors=True 
)
