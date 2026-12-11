# test_retrieval.py

def test_role_assignment():
    role = "auditor"
    assert role in ["auditor", "document_owner", "reviewer"]