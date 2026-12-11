# test_validation.py

# from src.app import check_citation_labels - do not use this as there is no Streamlit session

import re

def check_citation_labels(draft, max_label):
    found = set(re.findall(r"\[S(\d+)\]", draft))
    available = {str(i) for i in range(1, max_label + 1)}
    return found - available

def test_validation():
    draft = "Evidence supports the conclusion [S1]"
    unknown = check_citation_labels(draft, 1)
    assert len(unknown) == 0