from tools import symptom_to_disease, assess_severity

# Test 1: fever, cough, fatigue should match flu or COVID


def test_fever_cough_fatigue():
    result = symptom_to_disease("fever, cough, fatigue")
    assert "Flu" in result or "COVID" in result

# Test 2: headache and nausea should match migraine or food poisoning


def test_headache_nausea():
    result = symptom_to_disease("headache, nausea")
    assert "Migraine" in result or "Food Poisoning" in result

# Test 3: chest pain should find a match


def test_chest_pain_matches():
    result = symptom_to_disease("chest pain")
    assert "No matching condition found" not in result

# Test 4: unknown symptoms should return no match


def test_unknown_symptoms():
    result = symptom_to_disease("xyz, abc, qwerty")
    assert "No matching condition found" in result

# Test 5: uppercase symptoms should still match


def test_uppercase_symptoms():
    result = symptom_to_disease("FEVER, COUGH")
    assert "Flu" in result or "COVID" in result

# Test 6: chest pain and difficulty breathing should be HIGH


def test_high_severity():
    result = assess_severity("chest pain, difficulty breathing")
    assert "HIGH" in result

# Test 7: fever and vomiting should be MODERATE


def test_moderate_severity():
    result = assess_severity("fever, vomiting")
    assert "MODERATE" in result

# Test 8: mild headache should be LOW


def test_low_severity():
    result = assess_severity("mild headache, tiredness")
    assert "LOW" in result

# Test 9: unconscious should be HIGH


def test_unconscious_high():
    result = assess_severity("unconscious")
    assert "HIGH" in result

# Test 10: empty string should return LOW


def test_empty_symptoms():
    result = assess_severity("")
    assert "LOW" in result
