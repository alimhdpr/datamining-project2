# 04  The Last Performance at Sarv Manor

Sarv Manor Theatre · Closing night

A theatre director was killed on closing night. Two actors rehearsed each role. Only one performed. Witnesses also made claims about a meeting. Can your investigator distinguish what the archive proves from what remains uncertain?

Build one local Persian retrieval-augmented generation (RAG) system. The only starting inputs for each investigation are the case ID and medical report code. The suspect directory is for displaying names only. Use one fixed system across all ten test cases.

Materials and independent work

Use the Q4 folder. Setup.md covers installation and Format.md defines the required JSON fields. Keep Dataset.zip intact. Run locally after setup. Standard libraries and pretrained weights are allowed. No remote inference, API keys, prebuilt RAG chains, code assistants, hard-coded case answers or case-specific logic.

Dataset.zip contains data/cases.json, 1,000 records in each `data/{case_id}.jsonl`, data/practice_key.json, precedents.jsonl and corrections.json. DEV1 and DEV2 are for development. T01–T10 are for testing. A document ID is unique only within its case. Each record has an id and text.

## Recommended free local setup

The following tools are suggestions. You may choose a stronger local model, another embedding model or a different persistent vector database. Document your choices and keep inference local. No API key, paid service or cloud account is required.

- Embeddings · [multilingual-e5-small (ONNX)](https://huggingface.co/intfloat/multilingual-e5-small) with [ONNX Runtime](https://onnxruntime.ai/docs/get-started/with-python.html)
- Vector database · [Qdrant Local](https://github.com/qdrant/qdrant-client) in persistent mode
- Generation · [Qwen3-1.7B Q8_0 (GGUF)](https://huggingface.co/Qwen/Qwen3-1.7B-GGUF) with [llama-cpp-python](https://github.com/abetlen/llama-cpp-python)

For this setup only, from the Q4 folder, follow Setup.md to install the packages and run `python download_models.py` once. The script downloads and verifies both models (about 2.32 GB). After setup, run Q4-RAG.ipynb offline.

## Fictional rules of evidence

Only case records beginning exactly with [نهایی] are admissible. Evidence must refer to the correct encounter, role, meeting and dispute. Analogies establish no case facts.

The death time and final encounter are defined by the starting medical report. The sole companion at that encounter is the culprit. Each role has two named candidates. Only the matching performance slip establishes who performed.

A matching slip marked ناخوانا means the selection is unreadable. Report INSUFFICIENT_EVIDENCE for identity and name both candidates. Missing retrieval is a system failure. Report UNKNOWN for fields unresolved for that reason. Report every independently supported field.

The minutes list everyone present. The only lies are explicit attendance claims contradicted by those minutes. Report every liar. State whether the culprit lied. For an unreadable slip, report the status of each candidate and whether the relationship is determined.

Motive means the category of the linked dispute. CREDIT denotes taking credit for another person’s work, DEBT concerns repayment of borrowed funds, BLACKMAIL concerns payment for silence and CONTRACT concerns ending an agreement.

## A · Persistent archive

Represent each of the 12,000 original case records by one multilingual embedding in a persistent local vector database. Preserve original texts and case isolation. The 16 analogies require a separate index. Their embeddings must exclude IDs and labels. No extraction of case facts or solution paths at indexing time.

Report model identifiers, versions, device, dimensions, counts and key uniqueness. Demonstrate persistence after reopening. For three development queries compare the top five database IDs and scores against independent cosine calculations. Account for numerical differences and ties. These checks are outside the search budget.

## B · Controlled retrieval

Evaluate a dense cosine retriever and a hybrid retriever on the same archive. The hybrid ranking must use both vector similarity and lexical or identifier evidence. Document your scoring and tie policies. Both rankings must depend on vector database results.

Each investigation permits at most 10 case searches, each with one query of at most 200 characters and up to five distinct returned records. Scoring all records in the current case is permitted. The five-record limit applies per search to records returned for inference. Only their texts may be used as evidence in that investigation. Queries must be supported by initial inputs, generic search terms or earlier results from that run. No guessed document lookups or cross-run evidence. Log every attempt, including misses, with provenance, ranks and scores.

## C · Independent analogy search

For a retrieved linked dispute, make one additional vector-only search using just its normalized description without headings, tags or codes. Return the three highest cosine matches without label access during ranking. Record IDs, texts, labels and scores. Report the majority category, with rank one deciding a three-way tie. Without the dispute, return no analogies and an UNKNOWN vote. This search is outside the case budget.

## D · Local generation and verified verdict

Each investigation with a linked dispute requires exactly one local generation call, including oracle and patch runs. Supply the dispute and three retrieved analogies. Request an independent category and a substantive Persian justification. Do not supply a completed verdict or force a specific class. Preserve the exact prompt, unedited output, parsed proposal, reason and validation issues.

At most eight admissible case records and three analogies may be selected per investigation. The entire rendered input may contain at most 2,048 generator tokens, including formatting. Reserve output space separately. Without the dispute, skip generation and record the missing evidence as specified in Format.md.

For each test case, write the verified Persian report in the explanation field of predictions.json with inline document citations as specified in Format.md. No separate report file is required for Q4. Use a general, predeclared validation policy. Account for accepted and rejected claims, including every correction. Assess the category and reason separately for at least one actual response. No hand editing of results. An unsupported model claim must not appear as a verified fact.

## E · Controlled update

Use a copy of the archive after the six baseline runs in F. Apply only corrections.json to the two development records under their existing keys. Verify the old texts. No rebuilding, re-embedding of unchanged stored records or use of the patch as evidence. Repeat both hybrid investigations from their starting inputs. Document the changed and unchanged evidence and conclusions. Verify isolation of the original archive and test records.

## F · Evaluation and reproducibility

Before E, evaluate dense, hybrid and oracle on each original development case. Oracle receives the seven reference records directly without a case search. The other components and settings remain identical. Practice keys are restricted to oracle input and scoring. Report precision and recall on distinct selected IDs against the seven references, both zero for an empty selection. Report exact matches for identity, time, liar set and final motive, plus vote, model proposal, citation support and failure stage. Discuss limits of the two cases.

After E, freeze one non-oracle pipeline. Run it once per test case on the untouched archive. Include a ten-row summary, a complete investigation trace, runtime and limitations. No tuning on test outputs. The two diagnostic retrievers and analogy vote have no minimum accuracy requirement.

## Mandatory work

All parts A–F are compulsory. The generator is an experimental component of the submitted program. Record its output verbatim. An incorrect or malformed proposal does not reduce the base grade if correctly logged and handled.

The verified Persian verdict must be accurate and supported by citations. It is assessed independently of the raw proposal. Report uncertainty explicitly where required.

## Optional bonus · Verify 20 candidate responses

Use code to audit the 20 fixed Persian responses in Q4/Bonus.json. Each item is independent. Use only its own records, report code and the fictional evidence rules. You may read the entire item. The search and generation requirements of parts A–F do not apply to the bonus.

Label each claim SUPPORTED, CONTRADICTED or INSUFFICIENT_EVIDENCE. Give an overall verdict, identify the exact evidence needed and check the proposed citations independently. Follow the definitions and output contract in Format.md. Use one general procedure without manual labels or item-specific rules.

Print BONUS_RESULTS and the required JSON array in the executed Q4 notebook only. Each fully correct item earns 5% of the bonus. No extra file or model call is required. Raw generator accuracy earns no bonus and does not affect the base grade.
