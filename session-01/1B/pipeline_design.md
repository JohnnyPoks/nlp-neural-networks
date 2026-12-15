# Pipeline Design — University of Buea Admissions Enquiries

## Scope

The proposed system helps staff organise incoming admissions enquiries in English and French. It classifies messages and suggests a destination; it does not make admission decisions or independently verify payments.

## 1. Collect

**Inputs**
- Official admissions email.
- An authorised WhatsApp Business account.
- A University web enquiry form.

**Captured fields**
- Message text.
- Received timestamp.
- Source channel.
- Language, if known.
- A case identifier.

**Controls and difficulties**
- Obtain University approval before connecting any channel.
- Restrict access to authorised staff.
- Remove or mask personal identifiers where they are not needed.
- Define retention and deletion rules.
- Avoid collecting passwords, full payment credentials or unnecessary identity documents.

**Main difficulty:** the messages are spread across channels that may not share a common inbox or record format.

## 2. Clean and split

- Normalise whitespace and common formatting.
- Preserve meaningful punctuation, question marks and negation.
- Detect English and French; allow a message to be marked mixed or unknown.
- Tokenise the text.
- Detect obvious personal identifiers and replace them with placeholders before annotation or model use.
- Keep the original message only in the approved secure system when required for staff follow-up.

**Main difficulty:** informal spelling, abbreviations, code-switching, attachments and short messages can make language detection and cleaning unreliable. Over-cleaning may remove useful meaning.

## 3. Represent

Start with a simple TF-IDF representation as a baseline. If enough approved and labelled examples become available, compare it with multilingual sentence embeddings.

The representation must support both English and French. The current 30 reconstructed examples are for design illustration only and are too small and artificial to establish model performance.

**Main difficulty:** two messages with the same intent may use very different wording. Rare programme-specific terms may also be missing from a small dataset.

## 4. Model and act

The eventual classifier can suggest one of the enquiry categories, a priority and a destination queue.

Possible destinations include:
- Admissions support.
- Portal/technical support.
- Finance support.
- Registration or academic support.
- General enquiries.

The system should include a confidence threshold. Low-confidence cases, unclear requests and sensitive issues must go to a human. Staff remain responsible for replies and decisions.

**Main difficulty:** a wrong category can delay a student's request. Current deadlines, fees, admission status and payment confirmation must be checked against authorised sources, not guessed by the model.

## Hardest stage

**Collect** is the hardest stage in this case. The office first needs permission and a secure, consistent way to receive messages from the different channels. The actual message volume, channel split and category frequencies are currently unknown because no staff interview or operational dataset is available.

## Feasibility verdict

**Build a narrower version.** After staff validation and institutional approval, start with one channel and the five most frequent categories confirmed by the office. Use the classifier as a staff-assistance tool, not an autonomous admissions chatbot. Expand only after evaluating it on real, consented and staff-labelled examples.

## Assumptions still requiring confirmation

- Which channels the office actually uses.
- Approximate number of enquiries per admissions season.
- The most frequent enquiry categories.
- Which staff or departments handle each category.
- Whether the office can approve and support integration.
- The University's data protection, retention and access requirements.
