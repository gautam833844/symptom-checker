"""LangChain-based symptom assistant using a simple real tool-calling flow."""

import os
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from tools import (
    assess_severity,
    assess_severity_tool,
    symptom_to_disease,
    symptom_to_disease_tool,
)

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


class FallbackToolCallResponse:
    """Graceful stub used when no Groq API key is configured."""

    tool_calls = []
    content = "No live model configured. Using rule-based symptom analysis." 


class FallbackLLM:
    """Lightweight fallback for local development and test environments."""

    def bind_tools(self, tools):
        return FallbackToolSelector()


class FallbackToolSelector:
    def invoke(self, prompt):
        return FallbackToolCallResponse()


if GROQ_API_KEY:
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        groq_api_key=GROQ_API_KEY,
        temperature=0,
    )
else:
    llm = FallbackLLM()

TOOLS = [symptom_to_disease_tool, assess_severity_tool]


def _safe_empty_response() -> Dict[str, str]:
    return {
        "possible_conditions": "No matching condition found. Please describe your symptoms more clearly.",
        "severity": "LOW – Monitor symptoms at home. Rest well and stay hydrated.",
        "recommended_next_step": "Please provide a clearer symptom description so the tool can assist more accurately.",
        "safety_warning": "This is an educational symptom-assistance tool, not a medical diagnosis. Seek professional medical attention for serious or worsening symptoms.",
    }


def _build_structured_response(conditions: str, severity: str) -> Dict[str, str]:
    normalized_conditions = conditions or "No matching condition found. Please describe your symptoms more clearly."
    normalized_severity = severity or "LOW – Monitor symptoms at home. Rest well and stay hydrated."

    if "HIGH" in normalized_severity:
        next_step = "Seek urgent professional medical attention immediately. If this is a medical emergency, contact emergency services or go to the nearest emergency department."
    elif "MODERATE" in normalized_severity:
        next_step = "Please arrange a medical consultation soon and monitor symptoms closely. If symptoms worsen, seek urgent evaluation."
    else:
        next_step = "Monitor symptoms, rest, and stay hydrated. If symptoms worsen or continue, consider contacting a healthcare professional."

    return {
        "possible_conditions": normalized_conditions,
        "severity": normalized_severity,
        "recommended_next_step": next_step,
        "safety_warning": "This is an educational symptom-assistance tool, not a medical diagnosis. Do not treat this as a confirmed diagnosis.",
    }


def _conversation_history_to_text(conversation_history: Optional[List[Dict[str, Any]]]) -> str:
    if not conversation_history:
        return "No previous conversation context."

    parts = []
    for message in conversation_history:
        role = message.get("role", "user")
        content = message.get("content", "")
        if isinstance(content, dict):
            content = str(content)
        parts.append(f"{role}: {content}")
    return "\n".join(parts)


def run_agent(user_input: str, conversation_history: Optional[List[Dict[str, Any]]] = None) -> Dict[str, str]:
    """Run a simple tool-calling agent for symptom analysis.

    The LLM is asked to select the useful tool(s), then the tool results are turned into a
    predictable structured response that the UI can display safely.
    """
    try:
        if not user_input or not user_input.strip():
            return _safe_empty_response()

        history_text = _conversation_history_to_text(conversation_history)
        prompt = f"""You are a symptom-assistance assistant for an educational app.

Current conversation context:
{history_text}

User message: {user_input}

Use the available tool(s) that are relevant to this user message. Do not diagnose. Only assess symptoms and provide educational guidance.
Rules:
- Never say a condition is confirmed.
- If symptoms include emergency signs like chest pain, difficulty breathing, unconsciousness, severe bleeding, or stroke symptoms, recommend urgent professional care.
- This is not a medical diagnosis.
- Use the tool(s) before responding.
"""

        selection = llm.bind_tools(TOOLS).invoke(prompt)
        tool_calls = getattr(selection, "tool_calls", None) or []

        conditions = symptom_to_disease(user_input)
        severity = assess_severity(user_input)

        if tool_calls:
            for call in tool_calls:
                tool_name = call.get("name")
                tool_args = call.get("args", {})
                if tool_name == "symptom_to_disease_tool":
                    conditions = symptom_to_disease(tool_args.get("symptoms", user_input))
                elif tool_name == "assess_severity_tool":
                    severity = assess_severity(tool_args.get("symptoms", user_input))

        return _build_structured_response(conditions, severity)
    except Exception as exc:
        print(f"Agent error: {exc}")
        fallback_conditions = symptom_to_disease(user_input)
        fallback_severity = assess_severity(user_input)
        response = _build_structured_response(fallback_conditions, fallback_severity)
        response["recommended_next_step"] = "The app could not complete a full AI analysis, but the symptom tool results show a basic assessment. Please seek professional care if symptoms are serious or worsening."
        response["safety_warning"] = "This is an educational symptom-assistance tool, not a medical diagnosis. Please consult a qualified professional for medical advice."
        return response


if __name__ == "__main__":
    print(run_agent("I have fever, cough and fatigue", []))
