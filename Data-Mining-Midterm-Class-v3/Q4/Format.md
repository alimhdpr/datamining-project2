# Q4 · v3 · Output contract

Use JSON objects, arrays, strings and numbers. Preserve exact field names. Each reference to a case document is local to the current case. Use ASCII digits and preserve leading zeros.

## predictions.json

For each test case, write the verified Persian report in the explanation field of predictions.json with inline document citations as specified in Format.md. No separate report file is required for Q4.

An array of ten result objects in order T01 through T10. Each result contains the following fields.

| Field | Required value |
|---|---|
| case_id | Case ID |
| culprit | A Pnn ID, INSUFFICIENT_EVIDENCE for a verified unreadable slip with known candidates, or UNKNOWN for retrieval failure |
| crime_time | 24-hour HH:MM or UNKNOWN |
| lying_suspects | Sorted distinct array of Pnn IDs. Use [] for none and the string UNKNOWN if unresolved |
| motive | Final verified CREDIT, DEBT, BLACKMAIL, CONTRACT or UNKNOWN |
| evidence | Array of distinct document IDs of the form Dnnnn actually cited in explanation. Order is unrestricted |
| explanation | Verified Persian report with inline [Dnnnn] citations, including the candidate relationship. If evidence is missing, explain the gap |
| model_label | Original proposed category, or UNKNOWN if absent or unparsable |
| model_reason | Actual rationale as generated, even if wrong or in the wrong language. Use an empty string if absent |
| precedent_ids | Array of three Rnn IDs in retrieval order, or [] without a dispute |

## trace.json

A single object with 18 keys. Use DEV1_dense, DEV1_hybrid, DEV1_oracle, DEV1_patch and the same four suffixes for DEV2. Use T01 through T10 for the frozen pipeline. A patch run is a new investigation with the hybrid method on the corrected copy. Each value contains these fields.

* **case_id** is the base case ID. **output** is the complete result object above. For test cases it must equal the corresponding predictions entry.
* **searches** is an ordered array of case searches, empty for oracle. Each entry contains case_id, q (query text), parents (array of earlier returned D IDs used for this query, empty initially), and hits. Log only the records returned for inference (up to five per search). Scoring all records in the current case is permitted. Each hit contains id, rank (one-based returned position), dense_rank (one-based position under vector ranking), cos (cosine similarity), and score (final ranking score). Use cosine for this interface. Store a lexical component if used. Multiple hits may share a score. Break exact ties deterministically or state the database order.
* **selected** is an object keyed by a unique name of your choice per selected record. Each value has id and original text. Include only admissible records chosen for inference. Additional fields are allowed. Use {} if empty. Oracle can read the seven reference records directly. Its selected records must still be logged.
* **precedent_query** is the actual stripped description or an empty string. **precedents** is an ordered array of id, text, label and score objects. **vote** is the provisional category or UNKNOWN.
* **prompt** is the exact rendered model input. **input_tokens** is its integer token count. **raw** is the unedited generation. Use empty strings and zero tokens if skipped. Record any grammar or output restrictions separately.
* **errors** is an array of validation issues, empty if none. Explain any overrides in the log or notebook. Report the reason for a skipped call. Keep outputs visible even when the answer is wrong.

You remain responsible for semantic support, honest search logs and fresh outputs.

Preserve malformed responses in raw. Record parsing failures in errors. Do not repair model_label or model_reason by hand. Put the checked decision in motive and its support in explanation. Discuss unsupported wording in the notebook or log.

## Optional bonus · Verify 20 candidate responses

Use code to audit the 20 fixed Persian responses in Q4/Bonus.json. Each item is independent. Use only its own records, report code and the fictional evidence rules. You may read the entire item. The search and generation requirements of parts A–F do not apply to the bonus.

Label each claim SUPPORTED, CONTRADICTED or INSUFFICIENT_EVIDENCE. Give an overall verdict, identify the exact evidence needed and check the proposed citations independently. Follow the definitions and output contract in Format.md. Use one general procedure without manual labels or item-specific rules.

Print BONUS_RESULTS and the required JSON array in the executed Q4 notebook only. Each fully correct item earns 5% of the bonus. No extra file or model call is required. Raw generator accuracy earns no bonus and does not affect the base grade.

### Scope and input

Each V01–V20 object contains an independent evidence packet. These are fixed synthetic candidate responses, not outputs you must generate. Do not mix packets or use the A–F results. A program may read the entire packet directly. No vector search or language model is required for the bonus.

- `item_id` identifies the item. `report` gives the starting medical report code. `records` contains document IDs and Persian texts. Only matching final records with the exact prefix `[نهایی]` are admissible. Persian and Latin representations of the same digits are equivalent. All codes in your output must use Latin digits.
- `response` is the candidate answer. `claims` is its authoritative ordered list of atomic assertions. Evaluate those assertions without adding implications of your own. `citations` is the candidate’s proposed set of document IDs. An ID absent from this packet is invalid.
- `crime_time` asserts a time, `culprit` asserts a person ID, and `motive` asserts one of the four categories defined in the exam. For `attended` and `lied`, the Boolean `value` concerns the named `person` at the linked meeting. For `culprit_lied` it concerns the sole companion. Only false claims of attendance count as lies. The attendance and claimant lists are exhaustive. A person who made no such claim did not lie under these rules.

### Decision rules

Use **SUPPORTED** if the assertion holds in every interpretation consistent with the relevant records, **CONTRADICTED** if it holds in none and **INSUFFICIENT_EVIDENCE** otherwise. An unreadable selection leaves exactly the two named candidates possible. The overall verdict is CONTRADICTED if any claim is contradicted, SUPPORTED if all claims are supported, and INSUFFICIENT_EVIDENCE otherwise. Grade facts against the packet regardless of the citations.

For reproducible grading, `evidence` must be the union of the following required record types for **all** claims, including false and unresolved claims. Use only the records linked to the starting report and matching role, meeting or dispute. This is a fixed documentation requirement even when a smaller set would suffice logically.

| Field | Required documentation |
|---|---|
| crime_time | Medical report |
| culprit | Medical report, encounter, cast and performance slip |
| attended | Medical report, encounter and minutes |
| lied | Medical report, encounter, minutes and attendance claims |
| culprit_lied | Medical report, encounter, cast, performance slip, minutes and attendance claims |
| motive | Medical report, encounter and dispute |

The Boolean `citation_set_ok` means the supplied citation set exactly equals that union. Omitted, unrelated, draft or foreign records invalidate the set. This checks coverage, independently of whether the answer is true.

### Notebook output

Print **BONUS_RESULTS** alone on one line, immediately followed by one JSON array in the same saved text output. End that output after the array. Use exactly 20 objects, one per item in V01–V20 order. Each object has exactly these fields.

- `item_id` — original ID.
- `claim_labels` — array of labels in input claim order.
- `verdict` — overall label.
- `citation_set_ok` — JSON Boolean.
- `evidence` — array of distinct document IDs, in any order.

An item receives credit only when all five fields are correct and produced by the general procedure. Cite the required records even when the candidate cites the wrong ones. Keep your implementation visible in the notebook. Do not change predictions.json or trace.json for the bonus. Omitting the bonus has no effect on A–F.
