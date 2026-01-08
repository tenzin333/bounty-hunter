import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Setup your API Key (Replace with your actual key or use .env)
os.environ["OPENAI_API_KEY"] = ""

def scan_for_sqli(code_snippet):
    """
    Agent A: The Hunter. 
    Scans code for SQL Injection patterns.
    """
    
    # Initialize the Brain (High reasoning model)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    # The Hacker Prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a Senior Security Auditor. Analyze the provided code strictly for SQL Injection vulnerabilities. "
                   "If you find one, explain the vulnerability and provide a 'Proof of Concept' exploit string."),
        ("user", "Scan this code: {code}")
    ])

    # Build the Chain
    chain = prompt | llm | StrOutputParser()

    # Run the scan
    print("--- 🛡️ Hunter Agent is Scanning ---")
    result = chain.invoke({"code": code_snippet})
    return result

# --- TEST CASE ---
vulnerable_code = """
def get_user_data(username):
    query = "SELECT * FROM users WHERE username = '" + username + "';"
    cursor.execute(query)
    return cursor.fetchone()
"""

if __name__ == "__main__":
    report = scan_for_sqli(vulnerable_code)
    print(report)