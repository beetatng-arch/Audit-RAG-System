Audit RFI Evidence Assistant
A local Python prototype that helps prepare evidence-based responses to ICT audit requests for information (RFIs).

View the source code on GitHub

Project Overview
Preparing an audit response often means searching across policies, procedures, and other records, then checking whether those sources support the answer. I built the Audit RFI Evidence Assistant for my MSIT 5910 capstone to explore how retrieval-augmented generation (RAG) could support that workflow without replacing reviewer judgment.

The prototype searches for passages the signed-in demo user is authorized to see, uses those passages to draft a response, and displays the sources alongside the draft. A reviewer can inspect the evidence, edit the draft, and approve it for the current session. The prototype does not submit responses, certify compliance, or retain a permanent approval record.

I designed and implemented the workflow, documented the architecture, ran the baseline evaluation, and conducted the reviewer walkthrough. The application uses Python and Streamlit, Sentence Transformers for semantic matching, ChromaDB for storing and retrieving passages, and Ollama for local draft generation.

Architecture
DOCUMENT PREPARATION
Synthetic documents + role permissions
    |
    v
Extract text, split into passages, and create embeddings
    |
    v
Local ChromaDB index: passages, source details, permissions

QUESTION ANSWERING
RFI question + signed-in demo role
    |
    v
Embed the question and search ChromaDB with a role filter
    |
    v
Send only retrieved, authorized passages to local Ollama
    |
    v
Show draft, source passages, and citation-label feedback in Streamlit
    |
    v
Reviewer checks claims, edits the draft, and may approve it for the session
The two workflows share a local index. The role filter is applied before passages reach the language model. If no passage is returned, the application reports insufficient evidence without requesting a draft. The citation-label check confirms that labels point to retrieved passages; it does not determine whether those passages support the claims.

Baseline Results
I ran three automated component checks and a separate 20-case end-to-end evaluation on a local Windows workstation. All three component checks passed. They covered a simple text splitter, acceptance of a known citation label, and recognition of the Auditor role. The role check did not test retrieval filtering; restricted-evidence behavior was assessed separately in the end-to-end baseline.

The end-to-end baseline retrieved at most one passage per case.

Answerable: 10 of 12 passed. A passing draft answered the question without misrepresenting the authorized evidence.
Missing evidence: 4 of 4 passed. The response acknowledged insufficient evidence instead of inventing an answer.
Restricted evidence: 4 of 4 passed. The assigned role did not retrieve the restricted passage or disclose its answer.
Overall: 18 of 20 cases passed (90%) against the expected outcomes.
Median click-to-draft latency was 9.81 seconds, and the 95th percentile was 11.36 seconds. These measurements stopped when the draft appeared; they did not include source verification, editing, or approval.

What the Results Do—and Do Not—Show
Both failed drafts identified the expected main answer but misrepresented the source. In one case, a citation label passed the automated check even though the cited passage contradicted a claim. This was the most useful finding: a citation can make a claim easier to check without making it correct.

The 90% baseline pass rate is not a measure of retrieval relevance or a guarantee of answer accuracy. The evaluation used a small test collection, one retrieval setting, and no conflicting-source cases. I conducted the walkthrough myself, so it was not an independent usability study. The targets of 80% retrieval relevance and 50% reduction in total preparation time remain unverified.

The results support a local demonstration with synthetic or sanitized material, not production audit use. Next steps are to improve the accuracy of generated claims, rerun the two failed cases and the rest of the baseline, and involve independent reviewers in separate relevance and preparation-time evaluations.

Report Summary
My capstone report documents the audit evidence problem, the rationale for combining semantic retrieval with local generation, the prototype architecture, and the evaluation method. Its central conclusion is that authorized retrieval can give reviewers a starting point, but it does not establish that the draft accurately reflects its sources. Reviewers must check each material claim and distinguish what a policy requires from evidence that the control was actually performed.

Upcoming Materials
Downloadable public report summary — coming soon. The short summary is available above.
Captioned demo and transcript — coming soon.
