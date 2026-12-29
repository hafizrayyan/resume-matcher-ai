from src.matcher.taxonomy.normalizer import extract_skills

def test_go_not_in_google():
    assert "go" not in extract_skills("I use Google Sheets")["canonical_skills"]

def test_cpp_found():
    assert "cpp" in extract_skills("I write C++ daily")["canonical_skills"]

def test_empty_text():
    assert extract_skills("")["canonical_skills"] == []

def test_pyhton_found():
    assert "python" in extract_skills("I am expert in python")["canonical_skills"]

def test_node_with_java():
    assert "java" not in extract_skills("I have learned Node.js")["canonical_skills"]

def test_sklearn():
    assert "scikit-learn" in extract_skills("I have used sklearn for this project")["canonical_skills"]

def test_k8s():
    assert "kubernetes" in extract_skills("I deployed this project on k8s")["canonical_skills"]

def test_csharp_and_dotnet():
    skills = extract_skills("I build apps with C# and .NET")["canonical_skills"]
    assert "csharp" in skills and "dotnet" in skills

def test_skill_before_full_stop():
    assert "python" in extract_skills("I know Python.")["canonical_skills"]

def test_duplicates():
    result = extract_skills("Python, python and PY")
    assert result["canonical_skills"] == ["python"]

def test_only_spaces():
    assert extract_skills("   \n  ")["canonical_skills"] == []

def test_r_not_in_react():
    assert "r" not in extract_skills("React developer")["canonical_skills"]

def test_no_false_positives():
    text = "I excel at teamwork and good leadership at Google"
    assert extract_skills(text)["canonical_skills"] == []

def test_java_not_in_javascript():
    assert "java" not in extract_skills("JavaScript developer")["canonical_skills"]

def test_matched_aliases_sorted():
    result = extract_skills("Used sklearn and Postgres")
    assert result["matched_aliases"] == ["postgres", "sklearn"]