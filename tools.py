"""
Symptom Checker Tools
This module provides functions to map symptoms to possible diseases
and assess the severity of symptoms using keyword matching.
No external libraries are used - plain Python only.
"""

from langchain_core.tools import tool


# Dictionary mapping symptom keywords to possible diseases
SYMPTOM_DISEASE_MAP = {
    "fever": "Flu, COVID-19, Dengue",
    "cough": "Flu, COVID-19, Pneumonia, Common Cold",
    "fatigue": "Flu, COVID-19, Anemia",
    "headache": "Migraine, Dengue, Tension Headache",
    "nausea": "Food Poisoning, Migraine, Gastroenteritis",
    "vomiting": "Food Poisoning, Gastroenteritis",
    "chest pain": "Heart Issue, Pneumonia, Anxiety",
    "sore throat": "Common Cold, Strep Throat, Flu",
    "rash": "Allergy, Dengue, Chickenpox",
    "dizziness": "Vertigo, Low Blood Pressure, Anemia",
}


def symptom_to_disease(symptoms: str) -> str:
    """
    Maps comma-separated symptoms to possible diseases.

    Args:
        symptoms: A comma-separated string of symptoms (e.g., "fever, cough, fatigue")

    Returns:
        A formatted string listing possible conditions or a "no match" message
    """
    # Handle empty input
    if not symptoms or not symptoms.strip():
        return "No matching condition found. Please describe your symptoms more clearly."

    # Initialize a set to store unique diseases found
    diseases_found = set()

    # Split the input by comma and process each symptom
    symptom_list = [s.strip().lower() for s in symptoms.split(",")]

    # Check each symptom against the dictionary
    for symptom in symptom_list:
        # Check if the symptom matches any key in the dictionary (case-insensitive)
        for key, diseases in SYMPTOM_DISEASE_MAP.items():
            # Also check for partial keyword matches
            if key in symptom or symptom in key:
                # Split the disease string and add each disease to the set
                disease_list = [d.strip() for d in diseases.split(",")]
                diseases_found.update(disease_list)

    # If no diseases were found, return the "no match" message
    if not diseases_found:
        return "No matching condition found. Please describe your symptoms more clearly."

    # Sort diseases alphabetically for consistent output and format the result
    sorted_diseases = sorted(list(diseases_found))
    disease_string = ", ".join(sorted_diseases)

    return f"Possible conditions based on your symptoms: {disease_string}"


@tool
def symptom_to_disease_tool(symptoms: str) -> str:
    """Use this tool when the user describes symptoms and you need possible conditions. Input should be a comma-separated symptom list."""
    return symptom_to_disease(symptoms)


# Lists of severity keywords for assessment
HIGH_SEVERITY_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "unconscious",
    "stroke",
    "heart attack",
    "seizure",
    "paralysis"
]

MODERATE_SEVERITY_KEYWORDS = [
    "fever",
    "vomiting",
    "severe headache",
    "bleeding",
    "infection",
    "high temperature"
]


def assess_severity(symptoms: str) -> str:
    """
    Assesses the severity level of symptoms based on keyword matching.
    Checks HIGH severity first, then MODERATE, then defaults to LOW.

    Args:
        symptoms: A comma-separated string of symptoms

    Returns:
        One of three severity level messages:
        - "HIGH – Seek emergency care immediately. Call emergency services."
        - "MODERATE – Consult a doctor within 24 hours. Do not ignore symptoms."
        - "LOW – Monitor symptoms at home. Rest well and stay hydrated."
    """
    # Handle empty input - default to LOW severity
    if not symptoms or not symptoms.strip():
        return "LOW – Monitor symptoms at home. Rest well and stay hydrated."

    # Convert to lowercase for case-insensitive matching
    symptoms_lower = symptoms.lower()

    # Check for HIGH severity keywords first
    for keyword in HIGH_SEVERITY_KEYWORDS:
        if keyword in symptoms_lower:
            return "HIGH – Seek emergency care immediately. Call emergency services."

    # Check for MODERATE severity keywords
    for keyword in MODERATE_SEVERITY_KEYWORDS:
        if keyword in symptoms_lower:
            return "MODERATE – Consult a doctor within 24 hours. Do not ignore symptoms."

    # Default to LOW severity
    return "LOW – Monitor symptoms at home. Rest well and stay hydrated."


@tool
def assess_severity_tool(symptoms: str) -> str:
    """Use this tool to determine whether symptoms look low, moderate, or high urgency. Input should be a symptom list."""
    return assess_severity(symptoms)


# Test the functions with sample input
if __name__ == "__main__":
    # Test case 1: Common flu/COVID symptoms
    test_symptoms_1 = "fever, cough, fatigue"
    print(f"Input: {test_symptoms_1}")
    print(f"Disease Mapping: {symptom_to_disease(test_symptoms_1)}")
    print(f"Severity Assessment: {assess_severity(test_symptoms_1)}")
    print()

    # Test case 2: High severity symptoms
    test_symptoms_2 = "chest pain, difficulty breathing"
    print(f"Input: {test_symptoms_2}")
    print(f"Disease Mapping: {symptom_to_disease(test_symptoms_2)}")
    print(f"Severity Assessment: {assess_severity(test_symptoms_2)}")
    print()

    # Test case 3: Low severity symptoms
    test_symptoms_3 = "mild headache"
    print(f"Input: {test_symptoms_3}")
    print(f"Disease Mapping: {symptom_to_disease(test_symptoms_3)}")
    print(f"Severity Assessment: {assess_severity(test_symptoms_3)}")
