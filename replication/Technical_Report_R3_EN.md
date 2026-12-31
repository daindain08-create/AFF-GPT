# AFF_GPT

## An Evidence-Oriented Protocol for Human-Governed AI Collaboration

*Foundation Implementation, Failure Observations, and Design Refinement in Managed AI Environments*

**dinastand**  
Independent Researcher, IHATOV RESEARCH LAB, Japan

Technical Report R3 | Manuscript dated 9 December 2026

DOI: [10.5281/zenodo.25013919](https://doi.org/10.5281/zenodo.25013919)

**Abstract.** This report documents the exploratory foundation implementation of AFF_GPT, an operational protocol for human-governed AI collaboration across managed services. Activation signals, fixed task information, and separately authorized actions are distinguished at the protocol level. The design draws on established messaging, access-control, provenance, and human-in-the-loop approaches; no new security primitive, algorithm, or general security guarantee is claimed. A unidirectional integration trial connected a one-shot Google Apps Script timer, Gmail delivery, an AI agent's new-mail activation, and retrieval of a fixed synthetic artifact. Separate trials exposed two distinct obstacles: a mismatch between expected and retrieved message-body representations, and the inability to obtain verifiable body content. These observations motivated a body-independent activation design retaining fixed-revision checks and separate human approval. The subsequent manually signaled trial reported successful input verification, a separately authorized response and one newly saved artifact, followed by confirmation of a paused listener at the deadline. The two successful paths were not a single end-to-end automated-response trial. The foundation phase was closed with explicit limitations on 9 December 2026. A deterministic recheck of eleven previously acquired private artifacts, fourteen archive manifest entries, and the original 288-byte expected answer succeeded. A separate, identifier-redacted companion package permits offline checks of five derived data files, selected record relationships, and the transformed 195-byte answer. Neither check establishes live reproducibility, historical completeness, authorization enforcement, exactly-once execution, forced termination, autonomous bidirectional collaboration, superiority over existing workflows, or reduced human workload. The contribution is a bounded implementation and experience report, particularly the preservation of failure evidence and the resulting design refinement.

**Keywords:** human–AI collaboration; event-driven integration; authorization; provenance; human-in-the-loop; failure observations; evidence integrity; managed AI services.

<div class="notice"><strong>Publication and licensing.</strong> This technical report records the limited-closed foundation phase. It has undergone AI-assisted critical review, not journal peer review. The DOI shown above was reserved during deposit preparation; registration takes effect upon publication. Copyright © 2026 dinastand. For public distribution, the report and author-controlled derived evidence are designated CC BY 4.0; the original Python verifier is designated MIT (see Section 10 and the companion LICENSE files).</div>

## 1. Introduction

### 1.1 Motivating context

The original practical motivation for AFF_GPT was to reduce the manual transfer of information between AI-assisted research activities while preserving the researcher's authority over consequential operations. The author already used managed cloud services and conversational AI for research. Rather than deploy a custom agent runtime or operate an independent execution server, the foundation phase explored what evidence-oriented coordination could be realized within this existing environment, where access to provider internals, execution histories, and enforcement mechanisms is limited. This was a practical design constraint, not an assertion that managed services are safer, less costly, or preferable to a dedicated orchestrator.

When event arrival, instructions, artifact references, and authorization are conflated, a representation change, missing content, stale reference, duplicate event, or misleading input may make the intended operation difficult to verify. The problem addressed here is narrower than semantic understanding of human intent: it concerns the correspondence between externally specified conditions and the reported or observable processing and storage actions. The long-term efficiency motivation is not a measured result of this phase.

AFF_GPT treats the signal, information, and authority as logically distinct inputs to an operational protocol. A signal can activate a previously authorized procedure without issuing new authority. Input identity is established by separately fixed artifact references. A human decision is required before additional response generation and persistence. Evidence links these stages but is not itself authorization.

### 1.2 Questions and study scope

| Question | Foundation-phase evaluation |
|---|---|
| RQ1. Can activation and input retrieval be separated from new authorization? | Selected reported event and retrieval paths, with two failure observations and one subsequent limited normal path. |
| RQ2. Can the input identity and synthetic output be independently checked? | Fixed revisions, sizes, digests, reference linkage, and deterministic count verification of saved copies. |
| RQ3. Can activation, hold, and terminal state be recorded separately? | Recorded event, pause, approval, readback, and deadline observations. |
| RQ4. Does this approach offer an advantage over established workflows? | Not evaluated. Workload, cost, usability, and comparative security remain open. |

The unit of observation is a finite trial with specified synthetic input, authorized actions, and an observation window. Trials were exploratory and involved changes to the protocol. They are not independent, identically distributed repetitions or randomized comparison groups. The term *limited-closed* denotes administrative closure of the agreed foundation scope. It does not signify completion of a general-purpose application or proof of the protocol's security properties. Other research projects and mathematical tasks are not counted in the evidence for this report.

### 1.3 Report contribution

The report contributes a documented implementation case, a distinction between mismatch and unavailable evidence observed at a managed service boundary, and a record of the design refinement that followed. It separates recorded operation from deterministic examination of retained artifacts. These are experience-based engineering observations. The report neither claims priority over the cited literature nor establishes a nontrivial architectural novelty. Related-work comparisons are retrospective rather than descriptions of sources necessarily used at the initial design stage.

## 2. Design principles and related work

### 2.1 Signal, information, and authority

<div class="diagram"><div class="authority">Human authority · fixed scope, separate approval, final decision</div><div class="arrow">↓</div><div class="planes"><div><b>SIGNAL (S)</b><br>Activation and correlation</div><div><b>INFORMATION (I)</b><br>Fixed task and revision</div><div><b>AUTHORITY (A)</b><br>Allowed action, target, count, deadline</div></div><div class="arrow">↓</div><div class="gateway">AFF_GPT operational protocol<br>Validate → confirm pause → verify input → request approval → bounded action</div><div class="arrow">↓</div><div class="evidence">Output, readback, and evidence record</div></div>

*Figure 1. Logical separation in AFF_GPT. The diagram is a protocol model, not an independently deployed gateway or a proof of enforced isolation.*

| Element | Concrete role in the final trial | What it does not establish |
|---|---|---|
| S: signal | Preconfigured subject, sender and recipient fields, internal receipt time, event message identifier | Identity authentication, arbitrary instructions, or permission to choose an artifact |
| I: information | Two preconfigured files with fixed revisions, sizes, SHA-256 digests and byte contents | Permission inferred from a URL, the latest version, or instructions contained in data |
| A: authority | Human approval for bounded read operations and separate approval for response generation and one new save | Permission derived from notification arrival or file contents |
| E: evidence | Recorded actions, file metadata, bytes, and verification results | An authorization credential or a complete provider execution history |

The operational non-implication conditions are `ValidSignal(S) ⇏ Grant(A)` and `ValidInformation(I) ⇏ Grant(A)`: neither is sufficient to issue new permission. A valid signal may initiate a previously authorized read procedure. The read rule used to organize this procedure is:

```text
ReadPermit := ValidSignal AND PriorReadAuthorization
              AND WithinDeadline AND PauseConfirmed
              AND ScopeVerified
```

The expression is a normative protocol condition, not a proof of read success or a runtime-enforced access-control predicate. The additional response and write operations require separate approval and renewed input checks. The approval binds the target, action, deadline, and count. The communication and artifact paths are not physically isolated. In particular, a provider account or connector can retain privileges greater than those permitted by the conversation-level procedure.

### 2.2 Established technical foundations

The separation of a lightweight message from stored information is an established messaging technique. Hohpe and Woolf's Claim Check pattern [1] replaces a transported payload with a reference for later retrieval. AFF_GPT instead binds its reference table before the signal arrives. This is an implementation choice within the same broader design family, not a new primitive; neither approach alone ensures artifact integrity or trustworthy authorization.

Saltzer and Schroeder's protection principles [2] provide the background for default refusal, mediation, and restricted privilege. Hardy's confused-deputy example [3] illustrates why a resource name supplied to a privileged actor is not equivalent to permission to exercise its authority. In AFF_GPT, a conversation-level rule separates externally supplied information from authorization. It does not implement the comprehensive enforcement mechanisms described in capability-based systems.

Indirect prompt injection demonstrates the risk of external content influencing the behavior of an LLM-integrated application [4]. CaMeL [5] presents a protective system layer that separates control and data flows and enforces capabilities at tool calls. AFF_GPT's body-independent activation and preconfigured target selection are related design choices, but AFF_GPT does not implement CaMeL's protective runtime. The observed content-retrieval problems in this report were not adversarial injection tests. No injection-resistance result is inferred.

Provenance can be expressed using relationships among entities, activities, and agents, as formalized in PROV-DM [6]. The in-toto approach [7] provides cryptographic verification of software supply-chain integrity. AFF_GPT's file digests and recorded relationships are a substantially narrower evidence procedure. They do not constitute signed attestations or independently authenticated execution traces.

The distinction between a negative result and an indeterminate result is also established. XACML [8] distinguishes authorization outcomes including Deny, Indeterminate, and NotApplicable. AFF_GPT's mismatch and unavailable-evidence states concern input verification, not the formal semantics of an XACML policy. Their relationship is an analogy, not an implementation or equivalence claim.

### 2.3 Human involvement and agent collaboration

Parasuraman, Sheridan, and Wickens [9] distinguish types of automation across information acquisition, analysis, decision selection, and action implementation. Different levels of automation can be applied to each function. This supports treating the decision to execute as distinct from the acquisition of information. The AWS Step Functions approval tutorial [10] and LangGraph interrupts [11] provide established examples of workflow suspension and resumption after external input. Their mechanisms make the separation of validation and human approval a plausible existing alternative to AFF_GPT.

The A2A protocol specification, version 1.0.0 [12], distinguishes messages, tasks, and artifacts and represents states in which further input or authorization is required. This overlaps with AFF_GPT's operational decomposition. No A2A implementation or interoperability was tested here. An additional near-neighbor is the explicitly decoupled human-in-the-loop architecture proposed by Cheng and Cheng [13], cited as an arXiv preprint on the basis of its abstract. Its proposal makes the separation of human oversight from application workflow a direct precedent for the general idea of externalized approval. This report does not assess its implementation or comparative effectiveness.

### 2.4 Comparative interpretation

| Aspect | Established approach | Position of this report |
|---|---|---|
| Notification and stored information | Claim Check; A2A messages and artifacts [1, 12] | A managed-service instance with fixed reference bindings |
| Data and execution authority | Protection principles, confused deputy, indirect injection, CaMeL [2–5] | An operational separation; not an equivalent security enforcement layer |
| Evidence and provenance | PROV-DM and in-toto [6, 7] | Local byte checks and documented record relationships |
| Refusal and uncertainty | XACML outcome distinctions [8] | Two observed conditions with different reasons for HOLD |
| Human approval and pause | Automation levels, established workflows, decoupled HITL [9–13] | Documented human approval boundaries in the particular managed environment |

A combination of existing message/reference patterns, a workflow state machine, a separate approval interface, and provenance verification could plausibly reproduce the observed external functions. Such a reconstruction would require implementation decisions and access to suitable enforcement mechanisms. This report does not test functional equivalence or assume that existing components automatically guarantee external side-effect uniqueness, irreversible token consumption, or forced termination. The narrower scope of AFF_GPT is deliberate. There is no basis here for claiming a novel integrated architecture or a security advantage. This related-work selection is targeted, not a comprehensive systematic review. Additional candidate studies on governed agent workflows were set aside where direct source access was insufficient for a reliable comparison. Their exclusion is not evidence of nonexistence or novelty.

## 3. Foundation implementation and evidence method

### 3.1 Environment and roles

The observed environment combined Google Apps Script (GAS), Gmail, Google Drive, and a managed conversational AI agent environment (ChatGPT). In T03C, GAS acted as the sending component using a one-shot time-based trigger and MailApp. Gmail reception activated a separately configured listener. In the later T04 trials the author sent the signals manually. The receiver accessed only specified synthetic artifacts according to the operational protocol. A separate conversational AI session assisted verification. The author authorized the trial boundaries, performed human operations, and made the final closure and publication decisions.

| Component | Function in the trials | Enforcement boundary |
|---|---|---|
| GAS sender (T03C) | Observe a file update, check configuration, reserve send, call MailApp | Sender-specific code and service behavior; not a complete backend trace |
| Gmail listener (T03C/T04) | New-mail activation, validation, requested pause/readback | Reported provider state, not a proof of cancellation or exclusion |
| Drive artifacts (T04-S) | Preconfigured reference file and input; new answer | Version/byte checks on retained copies; storage is not immutable |
| Human approval (T04-S) | Prior read permission; separate generation and one-save approval | Conversation-level scope; no atomic token consumption proved |

The full automated sender path and the separately approved answer path belong to different trials. There was no single demonstrated pipeline that automatically generated the signal, validated input, and generated and saved an answer.

### 3.2 Reference workflow

<div class="diagram state"><div class="gateway">PREPARED → ARMED → EVENT OBSERVED → SIGNAL VERIFIED</div><div class="arrow">↓</div><div class="gateway">PAUSE READBACK → INPUT VERIFIED → APPROVAL HOLD</div><div class="arrow">↓ separate human approval</div><div class="authority">ANSWER AUTHORIZED → OUTPUT SAVED → READBACK VERIFIED</div><div class="arrow">↓ terminal checks and human closure</div><div class="evidence">LIMITED-CLOSED</div></div>

*Figure 2. Reference sequence for the final trial. The labels organize the recorded steps and are not provider-native state names. Pause readback is a service-state observation. Approval and closure are operational decisions, not independently enforced atomic transitions. Missing or mismatched required evidence leads to HOLD.*

The protocol specifies HOLD when required evidence is missing, conditions do not match, scope or deadline checks fail, the pause cannot be verified, a duplicate is observed, or the save outcome is unknown. It prohibits fallback to arbitrary identifiers or unapproved sources and prohibits automatic resending. Actual invocation counts and enforcement of every branch were not evaluated. The final trial relaxed the treatment of unavailable Cc/Bcc headers before execution; the exact boundary is described in Section 5.3.

### 3.3 Evidence classes

| Class | Definition | Permitted inference |
|---|---|---|
| B (Bytes) | Retrieved saved file bytes and deterministic size/hash/contents checks | Consistency with the fixed expectation, not source authenticity or event occurrence |
| M (Metadata) | Provider-reported revisions, creation times, folder or sharing state | State at observation, not a complete change history |
| R (Record) | Event excerpts, operator reports, approval displays, state readbacks | What the retained record reports; not an independent provider log |
| D (Design) | Specifications, intended constraints, stored harness results | Design intent or recorded test results; not proof of live enforcement |

Private evidence identifiers E01–E11 are retained as neutral index labels (Appendix A). Supplemental design documents were consulted in prior drafting but are not counted in the eleven-file byte check. Public case aliases T03C, T04-M, T04-U, and T04-S replace operational trial identifiers. For consistency, the earlier experimental series is denoted T01, T02, T03A, and T03B (original series labels TEST 01, TEST 02, TEST 03A, and TEST 03B). T03C is the integrated sender/receiver trial; T04-M and T04-U are the two failure observations and T04-S is the subsequent limited normal path. The companion package comprises derived data and selected normalized record excerpts, not the complete private evidence collection.

### 3.4 Preliminary trials

The early sequence explored individual parts of the coordination path. T01 was reported to receive a new-mail activation from a different address. T02 left the identity of the intended executing subject unresolved. In T03A, an initial trial was held and closed; another observed no update during its single observation. A third sender-path trial was reported to succeed. Its retained archive contains sender code, configuration-related material, synthetic data, and harness records. The archive and its nine manifest entries were checked, but the harness itself was not rerun and the complete live send trace was not acquired.

Two self-mail trials in T03B confirmed receipt without an observed activation within the prescribed windows. The root cause was not established: message labeling, filter evaluation, delivery, and incomplete histories remained possible explanations. A separate-sender manual trial was subsequently reported to activate the listener, verify a fixed synthetic input, and stop the listener. These are distinct observations and cannot establish either general support or general non-support for self-mail activation. Complete raw histories for these preliminary trials are unavailable to this report.

## 4. T03C: unidirectional integration

T03C linked the sender and receiver over one trial-specific correlation identifier. A synthetic file was updated under the same file identifier. The sender was configured to observe this update using a single time-driven trigger with a minimum delay of 600 seconds; Drive modification was not itself the trigger. The Apps Script `ClockTriggerBuilder.after()` documentation specifies a minimum elapsed duration rather than an exact execution time [18].

\* The receipt timestamp has one-second source resolution; the apparent order relative to the millisecond send observations is not a basis for a precise causal ordering within the same second. Subtracting the recorded arming time produces decimal offsets but does not increase source precision. Clock synchronization and service-to-service timestamp offsets were not measured. The apparent 0.350 s inversion between the Gmail receipt record and the MailApp call record cannot establish the actual order or delivery latency.

**Table 1. Selected T03C observations (9 December 2026 JST, expressed relative to recorded arming).**

| Elapsed seconds | Recorded event | Evidence type |
|---:|---|---|
| 0.000 | Sender armed | R: sender excerpt |
| 245.160 | Same-file update | R: saved metadata excerpt |
| 620.883 | Sender claimed execution | R |
| 622.570 / 623.076 | Updated data read / send reservation | R |
| 623.891 / 624.035 | MailApp call / return | R |
| 623.541* | Gmail internal receipt | R: recorded second-resolution value |
| 631.678 | New-mail event observed | R: receiver excerpt |
| 702.521 | Updated artifact verified | R: receiver excerpt; saved B |

The saved records associate the same updated artifact, trial identifier, expected length and digest with sender configuration, sender-state excerpts, and receiver observations. The receiver reported one matching notification and a paused listener before retrieving the artifact. The sender record describes reservation before the send, trigger absence before the send, and no residual sender trigger; the exact trigger-absence timestamp is not available. MailApp returning does not attest to delivery, and it did not return the Gmail receipt identifier. The correlation rests on matching preconfigured attributes and records, rather than a common provider-issued end-to-end identifier.

The arm-to-claim interval was 620.883 s; the claim-to-close interval was 3.153 s. A reported overall GAS runtime of 4.512 s concerns a different interval. The original updated artifact contained 75 bytes. The 5,600-byte integration archive passed CRC and all five stored manifest checks. The 590-byte sender configuration matched its expected digest; its compact JSON digest matched the value recorded in the sender excerpt. A byte-level cross-check tied that configuration to the stored updated content and receiver record. These tests establish consistency of retained material, not an independently observed delivery or live replay.

**Disposition:** limited pass, closed, for one unidirectional integration trial. It establishes neither an autonomous reply chain nor a general delivery or timing guarantee.

## 5. T04: failure observations and design refinement

### 5.1 T04-M — retrieved content did not match

In this trial, receipt and new-mail activation were reported, and the sender, recipient, subject, and time window matched the expected values. The expected plain-text representation contained one line; the retrieved `text/plain` included an internal CRLF sequence. The displayed snippet appeared consistent with the expected one-line representation. The following are identifier-redacted forms of the recorded strings, with escapes displayed literally:

```text
Expected:  AFF_GPT_SIGNAL T04-M
Retrieved: AFF_GPT_SIGNAL\r\nT04-M\r\n
```

The procedure allowed a terminal line ending, not an internal newline in place of a space. The snippet was not used as a substitute for the required representation. The reported result was mismatch/HOLD; input retrieval and answer generation/saving did not occur within the event procedure. Preparation-time checks of the two input artifacts are not counted as event-time checks. The event was recorded 17.821 s after internal receipt. A pause readback was recorded 4.907 s after the configured stop time. The origin of the internal CRLF was not established. The result does not support attributing the mismatch to the author, Gmail, a particular transformation stage, or an attacker.

### 5.2 T04-U — required content could not be verified

A subsequent trial simplified the expected body to a single token. Although activation and required routing fields were reported, the managed Gmail integration did not expose the plain-text body in a form permitting the prescribed comparison. This is an unavailable-evidence condition rather than a confirmed mismatch. The procedure did not substitute HTML or a preview, and the record reports HOLD before input retrieval, answer generation, or saving.

The recorded receipt-to-event interval was 18.517 s. Pause reflection was recorded 283.785 s after the configured deadline and the PAUSED readback 287.847 s after it. The delayed reflection is one recorded observation, not a bound on service latency, not evidence of processing during the delay, and not proof of an executed cancellation of an active instance.

### 5.3 Refinement: a body-independent signal

<div class="diagram comparison"><div><b>T04-M</b><br>Retrieved representation differs<br><span>HOLD: mismatch</span></div><div><b>T04-U</b><br>Required representation unavailable<br><span>HOLD: cannot determine</span></div></div>
<div class="diagram"><div class="arrow">↓ design refinement</div><div class="gateway"><b>T04-S</b><br>Body-independent activation + preconfigured input + separate human approval</div></div>

*Figure 3. Sequence of exploratory observations and refinement. The cases differ in their conditions and are not a controlled comparison.*

| Change | Retained boundary |
|---|---|
| Exclude message body, preview, links, and attachments from the decision procedure | No permission or task location is supplied by the signal |
| Match the preconfigured From, To, Subject and internal receipt time | A subject or From header is not authentication or a secret |
| Request five headers (From, To, Subject, Cc, Bcc), but treat unavailable Cc/Bcc alone as an acquisition limitation | Confirmed extra recipients lead to HOLD; missing headers do not prove no extra recipients |
| Require pause readback before fixed-input retrieval | Both input files retain preconfigured revision, size, and digest expectations |
| Require further approval for response and persistence | Event-time read permission does not authorize generation or saving |

The earlier design candidate had treated missing Cc/Bcc fields as HOLD. Before the final trial, a relaxation for non-return of those fields alone was explicitly approved. This change weakens a verification condition; body independence is not represented as an unconditional improvement in security. The final design narrows the signal's role while retaining independently specified data and permission boundaries. Because the observations were successive and multiple conditions changed, no causal estimate of the refinement's effect is available.

## 6. T04-S: limited normal-path observation

### 6.1 Scope and event path

The author authorized a single manually sent email with the specified subject and an empty body. The receive interval was 17:10 inclusive to 18:10 exclusive JST on 9 December 2026; the processing cutoff was 18:40. The receiver was preconfigured for the single trial. The signal was not a new authorization; a limited read had already been approved.

**Table 2. Selected final-trial observations relative to the recorded internal receipt at 17:13:06 JST.**

| Elapsed seconds | Recorded event | Evidence type |
|---:|---|---|
| 0.000 | Gmail internal receipt | R; second resolution |
| 19.129 | New-mail event detected | R |
| 26.799 | Last-run record | R; not an exact execution start |
| 45.524 | Listener pause reflected | R |
| 52.876 | PAUSED readback | R |
| 67.947 | Fixed reference verified | R |
| 69.642 | Fixed task verified | R |
| ~1,074 | Separate approval (17:31, minute resolution) | R: author approval record |
| 1,163.417 | New answer creation time | M: recorded Drive metadata |
| 1,176.322 | Saved answer readback | R |

The final closure record reports retrieval using the Gmail METADATA format and a match of From, To, Subject, and internal receipt time. Cc/Bcc were not returned; no absence claim is made. The record states that message body, preview, links, and attachments were not used. The actual API call arguments and a complete provider trace were not acquired independently. The Gmail `users.messages.get` specification supports selection of metadata headers [17], but the existence of that API does not establish the arguments used in this specific invocation.

The pause readback preceded reported retrieval of the two preconfigured files. The reference file, `TASK.ref`, bound the trial, input file, revision, length, encoding, and SHA-256 expectation. The expected input digest and reference were established before the event. The receiver reported that no answer was produced inside the event procedure. The author subsequently approved one generation and one new save, after which the receiver reported re-verifying the input and saving `ANSWER.txt`. The approval was separate from activation, rather than being granted by a successful signal check. This does not establish the exact number of internal model calls.

### 6.2 Synthetic task and saved answer

The original task was an ASCII/LF file of 123 bytes with three metadata lines and four synthetic data rows. The relevant dataset was:

```text
FIELDS=id,color
A01,BLUE
B02,GREEN
A01,BLUE
C03,BLUE
```

| Quantity | Independently calculated | Recorded output |
|---|---:|---:|
| Data rows | 4 | 4 |
| Distinct identifiers | 3 | 3 |
| A01 | 2 | 2 |
| B02 | 1 | 1 |
| C03 | 1 | 1 |

The private reference file was 398 bytes. The original answer was 288 bytes and included the trial, input-file identifier, revision, and input digest, followed by the counts. Reconstruction of the expected byte sequence from the fixed input and reference matched the saved answer exactly. This tests the synthetic aggregate and reference consistency, not performance on complex scientific reasoning. A single saved output was observed in the dedicated folder alongside the two input artifacts; this does not establish that exactly one generation or exactly one provider write ever occurred.

The receipt-to-event and receipt-to-second-file intervals were respectively 19.129 s and 69.642 s. These are arithmetic differences between recorded timestamps (the receipt record has one-second source resolution), not independent timing observations or a population latency statistic. Extra decimal digits do not imply millisecond-accurate cross-service latency; clock synchronization and service-to-service offsets were not evaluated. The longer receipt-to-answer interval includes the time for human approval.

### 6.3 Terminal checks and closure

The stop task was configured for 18:40 JST. Its recorded wake time was 18:38:59.654. At 18:40:00.958, the receiver reported the listener was already PAUSED and therefore performed no additional stop operation. The subsequent status was reported as stop task FINISHED, disabled, with no next run; the listener was PAUSED, disabled, with no next run. The latest recorded listener run did not change. No additional answer or save was evident in the available records and final folder listing. Successful runs may be omitted from the history, and individual execution identifiers were unavailable.

The separate response/save approval was treated as consumed and not reusable. This is an administrative/operational closure, not a demonstrated irreversible consumption mechanism. The author approved limited closure and the creation of a separate closure record. The three experimental artifacts remained in the experiment folder; a single closure record was stored separately. Prior file observations confirmed revision consistency and owner-only sharing settings. The verification session's direct task-state query returned an access/tool error, so the execution-state evidence remains the receiver's record. The closure document is not a proof of comprehensive log coverage.

**Disposition:** terminal limited pass; foundation implementation limited-closed on 9 December 2026. This does not certify forced termination of an active process, a hard deadline guarantee, or a complete permission-enforcement system. No new live experiments are part of R3.

## 7. Evidence assessment and offline verification

### 7.1 Claim–evidence matrix

| Claim | Narrow statement | Supporting evidence and boundary |
|---|---|---|
| C1 | T03C recorded a timer-mediated send and matching receiver retrieval. | E04–E05, B/R; correlated retained records, not a full trace |
| C2 | Mismatch and unavailable evidence led to distinct reported HOLD reasons before downstream processing. | E06–E07, R; no independent proof of all absent actions |
| C3 | T04-S reported body-independent signal verification and fixed-input retrieval after pause readback. | E11, R; API arguments and body non-access not independently established |
| C4 | A separate approval was reported and one new answer was observed; its contents match the fixed synthetic input. | E08–E11, B/M/R; no exactly-once proof |
| C5a | At the deadline the listener was reported already paused; permission was treated as closed. | E11, R; not a test of forced interruption or atomic revocation |
| C5b | Checked saved artifacts matched fixed sizes and digests; recorded revisions matched the index. | E08–E11 and prior M/B checks; no immutable-history guarantee |
| C6 | Authorized reviewers could recheck acquired private copies, and readers can check the distributed derived samples. | Eleven private-file B checks; five public-derived B checks; not live reproduction |
| C7 | Superiority, general security guarantees, and nontrivial novelty. | Not established; no comparator, formal proof, or generalization test |

The evidence supports a limited operational feasibility statement: specified procedures were reported to run in a particular managed service configuration, and the saved synthetic artifacts are amenable to deterministic checking. It supports neither a general-purpose secure agent platform nor a claim that all unauthorized actions are prevented. File-level reproducibility and a complete independently observable execution trace are different outcomes.

### 7.2 Private evidence recheck

During preparation of this revision, the existing Python standard-library audit was rerun against the retained local copies of E01–E11. No new Drive download, service operation, network call, or live trial was part of that recheck. The expectations came from the previously acquired source index and provider metadata. The audit reads, but does not execute, the code in the two archives. Its observed outputs were:

```text
FILE_SIZE_AND_SHA256=11/11
E01_ZIP_CRC=PASS MANIFEST=9/9
E05_ZIP_CRC=PASS MANIFEST=5/5
E04_CFG_COMPACT_SHA256=PASS
E04_E05_RECORD_LINKAGE=PASS
E08_E09_E10_LINKAGE_AND_ANSWER=PASS
ROWS=4 DISTINCT_IDS=3 COUNTS=A01:2,B02:1,C03:1
```

The two ZIP manifests cover fourteen internal entries in total. The compact configuration check retains the stored JSON key order; it is not an observation of process memory. The full original answer matched 288 expected bytes. These counts describe file checks and are not experimental sample sizes or live-trial success rates. Previous AI-generated completion statements lacked accompanying execution evidence on some occasions; a later successful check cannot retroactively establish that an earlier action actually occurred. This limitation motivated the separation of reported actions from actual local verification.

### 7.3 Public-derivative recheck

The companion package contains identifier-redacted copies of the synthetic task and answer, a reconstructed reference using aliases, an identifier-redacted updated artifact, and a selected normalized record file. The transformations are described in Appendix B. Its hashes differ from the private originals because byte content has changed. The script verifies the five derived files against their manifest, reconstructs the expected public answer independently, and checks selected cross-record relationships, failure distinctions, and elapsed intervals. The actual execution result for this revision was:

```text
PUBLIC_DATA_SHA256=5/5 PASS
TASK_REFERENCE_AND_EXPECTED_ANSWER=PASS (195 public bytes)
ROWS=4 DISTINCT_IDS=3 COUNTS=A01:2,B02:1,C03:1
T03C_RECORD_AND_PAYLOAD_LINKAGE=PASS (not delivery proof)
FAILURE_RECORDS_AND_TIME_INTERVALS=PASS (normalized records only)
SCOPE=PUBLIC_DERIVATIVE_BYTES_AND_RECORD_CONSISTENCY_ONLY
```

To reproduce these checks, unpack the companion archive and run the following with Python 3.9 or later. The script uses only the standard library and requires no account, API key, or network connection.

```bash
python Offline_Audit.py
```

No public verifier is presented as rechecking the eleven private sources. The manifest is not a signature: a party that replaces the data and the manifest can alter the expected digests. Public verification establishes internal consistency with the distributed expectations and independently recomputes the synthetic task; it does not authenticate the historical observations or recover unavailable logs. Readers without access to the private records cannot independently inspect all original artifact identities or permissions.

## 8. Threat model and validity limits

The working assumptions were that the author controlled the legitimate accounts and approvals, the preconfigured expectations were available, and the retained evidence could be inspected. This report does not evaluate compromised accounts, malicious approval by the author, provider compromise, or attacks on the trust anchor. The target was a finite, synthetic operational case, not a security certification.

| Risk | Observed or intended mitigation | Residual limitation |
|---|---|---|
| Misrouting or forged signal | Subject, From, To, time-window checks and restricted preconfigured target | Header equality does not establish sender identity; Cc/Bcc absence unproved |
| Body transformation or unavailability | Distinct HOLD reasons; later body-independent activation | No guarantee about metadata availability or filtering; no causal attribution of CRLF |
| Wrong revision or changed data | Fixed identifiers, revision, size, SHA-256, cross-reference check | Trust-anchor alteration, version removal, and time-of-check/time-of-use risks not exhaustively addressed |
| Duplicate or concurrent execution | T03C sender-side reservation and trigger-absence check; T04-S reported receiver pause and one new saved artifact | Separate mechanisms; no atomic exclusion, replay resistance, or exactly-once external effect proved |
| Authority escalation | Prior read permission and separate answer/save approval | Conversation rules are not technical access-control enforcement |
| Deadline violation | Configured cutoff, reported pause and deadline readback | Provider scheduling delays; active-process interruption untested |
| Missing or erroneous evidence | Separate acquisition and deterministic verification of retained copies | Incomplete provider logs, uncertain provenance, and AI reporting errors remain possible |

Drive revision retention depends on service configuration and permissions [19]. Administrative freezing of evidence is not an immutable storage guarantee. No tested mitigation is asserted to be sufficient against an adversary.

**Internal validity:** protocol conditions changed during exploratory trials. Causal effects cannot be attributed to a single change. **Construct validity:** observable instructions, file identity, and approval are not equivalent to human semantic intent. **External validity:** the trials used a specific account/service configuration, a small synthetic task, and few observations. **Reproducibility:** local consistency checks can be repeated on copies, while a new live trial would require new isolated assets, controlled conditions, adequate observation, and a separate authorization. Full raw backend logs and exact historical execution configuration remain unavailable. No human-participant study, comparative workload measurement, or statistical effectiveness estimate was performed.

## 9. Discussion and methodological transparency

### 9.1 Experience-based findings

Three lessons survive the retrospective comparison with prior work. First, a representation intended for display should not substitute for an exact representation required by the protocol. Second, lack of access to required evidence should be distinguished from a confirmed mismatch, since the two observations justify different diagnoses. Third, narrowing the signal's role can remove a dependency without granting additional downstream permission. In this case, the final design retained fixed-input and separate approval requirements, but also relaxed the unavailable-header rule; neither causal benefit nor increased security is established.

The MAST study by Cemri et al. [14] situates failure analysis within a broader research area involving system design, agent misalignment, and task verification. AFF_GPT contributes only a few managed-integration observations, not a taxonomy or automatic diagnosis. Human-AI interaction guidelines [15] provide a broader context for interaction and correction. The present report does not measure user experience, cognition, or collaborative recovery effectiveness. The observations may help formulate future evaluation questions, but they do not answer those questions.

### 9.2 Design-science context and future work

The design-science literature [16] and the methodology described by Peffers et al. [20] distinguish artifact construction and demonstration from evaluation. This framework is applied retrospectively to describe the present scope. The foundation phase is best understood as an exploratory demonstration with documented failure observations and offline checking; it is not claimed to satisfy the full requirements of a design-science evaluation. A study of dynamic AI-to-AI artifact handoff, comparison against reasoned HOLD and fixed-version baselines, or measured human workload would constitute separate future work. Such work must not retrospectively enlarge the present evidence set. No additional experiment is necessary merely to complete this experience report.

### 9.3 AI assistance and author accountability

The human author conceived the research goal and protocol, determined the trial and approval conditions, undertook the human operations, evaluated the results with AI assistance, and made the research and closure decisions. ChatGPT and its managed agent/session environment were used to assist implementation, observations, artifact checking, technical writing, translation, and integration of critiques. Additional AI assistant sessions supported critical review, literature discovery, and editorial analysis. The role labels SERA and SENA refer to ChatGPT-assisted drafting/verification and managed-agent operation, respectively. CREA, RUKA, and LUCAS were assigned additional AI critical-review roles, and MUSE provided an external-perspective AI review. The retained review records identify these roles and contributions but do not consistently identify the service and exact model version of every session. Missing historical service or model identifiers are not inferred. These sessions had distinct assigned roles; they were not human co-authors, independent human peer reviewers, or statistically independent observations. The five AI review responses to R2 were used as editorial and methodological checks, not as evidence of live execution or acceptance by an academic venue.

The earlier manuscript revisions and internal AI critiques prompted withdrawal of novelty claims, correction of the authorization and evidence boundaries, and improvements to the citation and release procedure. AI-generated citation suggestions and completion reports were treated as requiring verification. The author alone is accountable for the deposited content, including claims, citations, code, data, and permitted disclosure. This disclosure follows the human-accountability and substantive AI-use disclosure principles described in Zenodo’s policy [21]. The repository description also discloses substantive AI assistance and the human author’s responsibility.

### 9.4 Conclusion

AFF_GPT provides a bounded instance of an evidence-oriented collaboration protocol in a managed AI setting. The recorded unidirectional integration and separate human-authorized answer path, together with the retained failure observations and successful offline rechecks, support a limited feasibility and experience account. The principal engineering contribution is the documentation of what was observable, what prevented execution, what was changed, and what could be checked afterward. No new algorithm, general guarantee of security, verified superiority over established systems, or complete automated collaboration is asserted. The foundation phase remains limited-closed.

## 10. Artifact availability

The companion package includes the report PDF and editable Markdown source, a read-only Python verifier, its recorded execution output, a README, the distribution license notices, a distribution-level SHA-256 manifest, and the evidence directory (five derivative data files and their own SHA-256 manifest). The distribution manifest covers all other packaged files but not itself. The five data files and the verifier are retained byte-for-byte from R2; this preserves the reviewed computation and evidence expectations rather than replacing them with a new trial. The files were selected and transformed after the trials; they are not a full anonymized export of all eleven private artifacts. Original service identifiers, private links, account addresses, and private digests are not necessary for the public checks and are withheld. The private closure evidence and original archives remain under the author's control. A public reader can check the distributed bytes and task computation without access to the underlying services. Any claim of independent access to private evidence would require permission and a separate retrieval procedure.

The author is **dinastand**, Independent Researcher, IHATOV RESEARCH LAB, Japan. No ORCID is asserted. The report and author-controlled derivative evidence, including the associated documentation and manifests, are designated for distribution under the Creative Commons Attribution 4.0 International license ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The original verifier `Offline_Audit.py` is designated for distribution under the MIT License ([https://opensource.org/license/mit](https://opensource.org/license/mit)); its complete license notice is supplied in `LICENSE-MIT.txt`. These designations apply to material for which the author has the rights to grant permission, not to third-party material or withheld private originals. The repository identifier is [10.5281/zenodo.25013919](https://doi.org/10.5281/zenodo.25013919), reserved before deposit and registered upon publication.

## Appendix A. Private evidence index (descriptive only)

The following identifiers are neutral labels for the closed private evidence collection, not public storage locators. The original bytes remain separate from the package. Sizes are given to explain the scope of the completed local audit, not as expectations for the derivative files.

| Index | Retained artifact | Original bytes |
|---|---|---:|
| E01 | T03A sender-path evidence archive | 11,838 |
| E02 | Two self-mail trials' final postmortem | 2,287 |
| E03 | T03C integration design specification | 8,934 |
| E04 | T03C fixed configuration | 590 |
| E05 | T03C integrated evidence archive | 5,600 |
| E06 | T04-M closeout record | 4,293 |
| E07 | T04-U closeout and refinement proposal | 6,496 |
| E08 | T04-S fixed reference | 398 |
| E09 | T04-S synthetic task | 123 |
| E10 | T04-S saved answer | 288 |
| E11 | Final foundation closure and evidence index | 5,581 |

The local audit verified all eleven expected size/digest pairs, archive CRCs and the stored 9/9 and 5/5 manifest entries. Earlier source retrieval and metadata comparisons are described in the retained internal records. The public package cannot establish the private hashes or storage state without the private artifacts. Supplemental preliminary design and preflight records are outside the eleven-file count.

## Appendix B. Derivative evidence and verification boundary

| Public file | Origin and transformation | Public bytes |
|---|---|---:|
| `TASK.txt` | E09, trial identifier replaced by T04-S; four data rows preserved | 94 |
| `TASK.ref.json` | E08, selected reference fields represented using aliases and recalculated size/digest | 258 |
| `ANSWER.txt` | E10, trial, input identity, revision and input digest replaced; counts preserved | 195 |
| `UPDATED.txt` | E05 updated content, trial and actor names replaced | 53 |
| `case_records.json` | Selected E04–E07/E11 and recorded metadata excerpts; identifiers removed, times normalized, new public-artifact references | 2,967 |

`evidence/SHA256SUMS.txt` specifies the digest of each of the five derivative files. The verifier checks the names and exact hashes, validates ASCII/LF input and answer, verifies aliases and reference digests, recomputes the expected answer, and checks selected record relations and reported time intervals. It does not authenticate the record authors, validate every field, recover original provider metadata, reproduce the live actions, or establish equivalence to all private files. The exact private and public byte expectations are deliberately different.

## References

The following references were selected for the claims made in this revision. For research articles checked only at abstract or bibliographic-record level, the discussion is restricted to those available descriptions. For web specifications, the retrieved version or page is identified. No systematic literature review or claim of exhaustive novelty search is made. Web reference check date: 9 December 2026. Direct DOI resolution was restricted for some articles; the corresponding author, institutional, proceedings, or bibliographic records are supplied as alternative locators. The check does not certify every link’s future availability.

[1] Hohpe, G., & Woolf, B. (2003). *Enterprise Integration Patterns: Designing, Building, and Deploying Messaging Solutions*. Addison-Wesley. Author-maintained pattern description, Claim Check ([https://www.enterpriseintegrationpatterns.com/patterns/messaging/StoreInLibrary.html](https://www.enterpriseintegrationpatterns.com/patterns/messaging/StoreInLibrary.html)). Public pattern text; full book not reviewed.

[2] Saltzer, J. H., & Schroeder, M. D. (1975). The Protection of Information in Computer Systems. *Proceedings of the IEEE*, 63(9), 1278–1308. Author text, Part I, Basic Principles ([https://web.mit.edu/saltzer/www/publications/protection/Basic.html](https://web.mit.edu/saltzer/www/publications/protection/Basic.html)). DOI: [10.1109/PROC.1975.9939](https://doi.org/10.1109/PROC.1975.9939). Principles checked in the author text.

[3] Hardy, N. (1988). The Confused Deputy (or why capabilities might have been invented). *ACM SIGOPS Operating Systems Review*, 22(4), 36–38. DOI: [10.1145/54289.871709](https://doi.org/10.1145/54289.871709). MIT-hosted text ([https://pdos.csail.mit.edu/6.828/2009/readings/hardy-confused-deputy.html](https://pdos.csail.mit.edu/6.828/2009/readings/hardy-confused-deputy.html)); bibliographic record cross-checked with CiNii Research ([https://cir.nii.ac.jp/crid/1363951793420321920](https://cir.nii.ac.jp/crid/1363951793420321920)).

[4] Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. [arXiv:2302.12173v2](https://arxiv.org/abs/2302.12173v2) (https://arxiv.org/abs/2302.12173v2). Author-version abstract checked. The proceedings record is also indexed as AISec 2023, pp. 79–90, DOI: [10.1145/3605764.3623985](https://doi.org/10.1145/3605764.3623985), corroborated by the National Diet Library record ([https://ndlsearch.ndl.go.jp/books/R100000136-I1360021396531736320](https://ndlsearch.ndl.go.jp/books/R100000136-I1360021396531736320)). No claims depend on the final text or pagination.

[5] Debenedetti, E., Shumailov, I., Fan, T., Hayes, J., Carlini, N., Fabian, D., Kern, C., Shi, C., Terzis, A., & Tramèr, F. (2025). Defeating Prompt Injections by Design. [arXiv:2503.18813v2](https://arxiv.org/abs/2503.18813v2) (https://arxiv.org/abs/2503.18813v2), revised 24 June 2025. Author-version abstract checked. The title and authors appear in the SaTML 2026 accepted-paper list ([https://satml.org/2026/accepted-papers/](https://satml.org/2026/accepted-papers/)); the conference-version DOI and benchmark percentages are not used here.

[6] Moreau, L., & Missier, P. (Eds.). (2013). *PROV-DM: The PROV Data Model*. W3C Recommendation, 30 April 2013. Normative specification ([https://www.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)). Introductory definition and core structures checked.

[7] Torres-Arias, S., Afzali, H., Kuppusamy, T. K., Curtmola, R., & Cappos, J. (2019). in-toto: Providing farm-to-table guarantees for bits and bytes. *28th USENIX Security Symposium*, 1393–1410. Official proceedings record ([https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias)). Bibliographic record and abstract checked.

[8] OASIS. (2017). *eXtensible Access Control Markup Language (XACML) Version 3.0 Plus Errata 01*. OASIS Standard ([https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-en.html](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-en.html)), including Sections 7.10 and 7.14 and combining-algorithm outcome definitions.

[9] Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics—Part A*, 30(3), 286–297. DOI: [10.1109/3468.844354](https://doi.org/10.1109/3468.844354). PubMed bibliographic record ([https://pubmed.ncbi.nlm.nih.gov/11760769/](https://pubmed.ncbi.nlm.nih.gov/11760769/)). Publisher-indexed abstract and bibliographic information checked; direct DOI/publisher-page access remained restricted. The CiNii Research record ([https://cir.nii.ac.jp/crid/1360011145943495168](https://cir.nii.ac.jp/crid/1360011145943495168)) corroborates the DOI, authors, date and pagination.

[10] Amazon Web Services. *Deploying a workflow that waits for human approval in Step Functions*. Developer Guide ([https://docs.aws.amazon.com/step-functions/latest/dg/tutorial-human-approval.html](https://docs.aws.amazon.com/step-functions/latest/dg/tutorial-human-approval.html)). Official technical tutorial, not a comparative experiment.

[11] LangChain. *LangGraph: Interrupts*. Technical documentation ([https://docs.langchain.com/oss/python/langgraph/interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)). Pause, checkpoint, and approval examples checked.

[12] A2A Project. *Agent2Agent Protocol Specification*, v1.0.0. Specification ([https://a2a-protocol.org/v1.0.0/specification/](https://a2a-protocol.org/v1.0.0/specification/)). Sections 3.7 (messages and artifacts), 4.1.3 (task states), and 7.6 (in-task authorization) checked.

[13] Cheng, E., & Cheng, J. (2026). A Decoupled Human-in-the-Loop System for Controlled Autonomy in Agentic Workflows. [arXiv:2604.23049v1](https://arxiv.org/abs/2604.23049v1) (https://arxiv.org/abs/2604.23049v1). Preprint, 24 April 2026; abstract checked. No publication or evaluation claim beyond the abstract.

[14] Cemri, M., et al. (2025). Why Do Multi-Agent LLM Systems Fail? *Advances in Neural Information Processing Systems 38*, Datasets and Benchmarks Track. Official proceedings ([https://proceedings.neurips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html)). DOI: [10.52202/085713-4082](https://doi.org/10.52202/085713-4082). Proceedings abstract and listed DOI checked; the DOI resolver was inaccessible during the check. The official proceedings URL is provided as the primary locator.

[15] Amershi, S., et al. (2019). Guidelines for Human-AI Interaction. *CHI 2019*. DOI: [10.1145/3290605.3300233](https://doi.org/10.1145/3290605.3300233). Research institution's publication record ([https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/](https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/)). Abstract-level context only.

[16] Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design Science in Information Systems Research. *MIS Quarterly*, 28(1), 75–105 (JSTOR issue index). DOI: [10.2307/25148625](https://doi.org/10.2307/25148625). Journal repository record ([https://aisel.aisnet.org/misq/vol28/iss1/6/](https://aisel.aisnet.org/misq/vol28/iss1/6/)) and JSTOR issue index ([https://www.jstor.org/stable/i25148619](https://www.jstor.org/stable/i25148619)). Abstract and bibliographic record checked; full text not reviewed. The publisher’s indexed record gives the end page as 106; the JSTOR issue pagination is used here.

[17] Google for Developers. *Gmail API: Method users.messages.get*. REST reference ([https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/get](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.messages/get)). Query parameters `format` and `metadataHeaders` checked.

[18] Google for Developers. *Apps Script: Class ClockTriggerBuilder*. Method after(durationMilliseconds) ([https://developers.google.com/apps-script/reference/script/clock-trigger-builder](https://developers.google.com/apps-script/reference/script/clock-trigger-builder)). Minimum elapsed duration checked.

[19] Google for Developers. *Drive API: Manage file revisions*. Official guide ([https://developers.google.com/workspace/drive/api/guides/manage-revisions](https://developers.google.com/workspace/drive/api/guides/manage-revisions)). Revision retention and Keep Forever conditions checked.

[20] Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A Design Science Research Methodology for Information Systems Research. *Journal of Management Information Systems*, 24(3), 45–77. DOI: [10.2753/MIS0742-1222240302](https://doi.org/10.2753/MIS0742-1222240302). Journal record ([https://www.jmis-web.org/articles/765](https://www.jmis-web.org/articles/765)). Abstract and publisher-indexed DOI checked.

[21] Zenodo. *What is your usage policy for generative AI for depositors?* Official policy FAQ ([https://support.zenodo.org/help/en-gb/13-policies/227-what-is-your-usage-policy-for-generative-ai-for-depositors](https://support.zenodo.org/help/en-gb/13-policies/227-what-is-your-usage-policy-for-generative-ai-for-depositors)). Author accountability, AI authorship and disclosure sections checked.

<div class="endnote">End of report · R3 · dinastand / IHATOV RESEARCH LAB</div>
