"""
LangChain Agent for AI Symptom Checker
This module integrates the symptom checker tools with a Groq LLM
using LangChain's agent framework to provide conversational interactions.
"""

# Load environment variables from .env file
from tools import symptom_to_disease, assess_severity
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Import required LangChain modules and tools

# Initialize the Groq LLM with specified model and temperature
llm = ChatGroq(model="llama-3.1-8b-instant",
               groq_api_key=GROQ_API_KEY, temperature=0)

# Define the tools that the agent can use
tools_info = {
    "SymptomMapper": {
        "func": symptom_to_disease,
        "description": "Identifies possible diseases from symptoms. Input must be a comma-separated string like: fever, cough, fatigue"
    },
    "SeverityAssessor": {
        "func": assess_severity,
        "description": "Assesses how urgent the symptoms are. Input must be a comma-separated symptoms string. Returns HIGH, MODERATE or LOW severity."
    }
}

# Initialize conversation memory manually
chat_history = []

# Function to run the agent with error handling


def run_agent(user_input: str) -> str:
    """
    Runs the agent with the given user input and returns the response.

    Args:
        user_input: The user's symptom description or query

    Returns:
        The agent's response string, or an error message if processing fails
    """
    try:
        # Store the user input in chat history
        chat_history.append({"role": "user", "content": user_input})

        # Extract symptoms from the user input and call the tools
        symptoms_mapped = symptom_to_disease(user_input)
        severity = assess_severity(user_input)

        # Create a response combining tool results
        tool_results = f"\nSymptom Analysis:\n{symptoms_mapped}\n\nSeverity Assessment:\n{severity}"

        # Get LLM response about these findings
        response = llm.invoke(f"""Based on these findings about the patient's symptoms:
        
{tool_results}

Please provide helpful guidance and recommendations. Remember this is not professional medical advice.""")

        # Store the assistant response in chat history
        chat_history.append({"role": "assistant", "content": response.content})

        return response.content
    except Exception as e:
        print(f"Error: {e}")
        return "Sorry, I could not process your request. Please check your API key and try again."


# Test the agent with a sample input
if __name__ == "__main__":
    result = run_agent("I have fever, cough and fatigue")
    print(result)
