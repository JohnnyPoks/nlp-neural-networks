# Project 1B — The Pipeline Nobody Has Built Yet

## University of Buea Admissions Enquiry Management

### Problem

A university admissions office may receive repeated questions through email, WhatsApp and online forms. Reading and sorting every message manually can take staff time, especially when enquiries arrive in both English and French. This project proposes a small NLP-supported system to classify enquiries and route them to the appropriate staff.

### Data and method

The sample contains 30 reconstructed enquiries in English and French. The examples were written using publicly available University of Buea admissions information as context. They are not real student messages and were not collected from the Admissions Office. No staff interview has been conducted, so actual enquiry volume, channel usage and staff procedures remain unverified.

Each example has a manually assigned enquiry category, priority and expected action. The notebook checks the dataset and summarises its language and category distribution. These counts describe the constructed sample only; they are not statistics about the University.

### Four-stage pipeline

1. **Collect:** receive enquiries from authorised email, WhatsApp Business and web-form channels. Store the message, time and channel securely.
2. **Clean and split:** remove unnecessary formatting, preserve meaningful punctuation, identify English or French, and split the message into tokens. Protect personal information during ingestion.
3. **Represent:** convert text into numerical features. A simple TF-IDF representation can be the first baseline; multilingual embeddings can be considered later.
4. **Model and act:** classify the enquiry, assign a priority and suggest a destination office. Low-confidence, sensitive or unusual cases go to a staff member.

### Hardest stage

The hardest stage is **Collect**. Messages may be scattered across different channels, and the office would need approved access, consistent records, privacy safeguards and a reliable way to connect each channel. Without these foundations, a classifier cannot help staff consistently. The current reconstructed dataset does not prove how many messages arrive or where they arrive.

### Feasibility verdict

**Build a narrower version.** Begin with one authorised channel and the five most common enquiry categories, once the office confirms what those categories are. The system should suggest a category and destination rather than automatically make decisions or send unverified answers. Staff must continue to handle admission decisions, payment disputes, appeals and deadline confirmation.

### Limitations and next steps

The examples are reconstructed and cannot be used to claim real-world accuracy. No staff interview or operational measurement has been completed. The next step is to validate the workflow with an authorised staff member, obtain approval for data handling, collect consented representative messages, and have staff label them. Only then should a classifier be trained and evaluated.

### Anticipated failure cases

- An unclear message such as “I need help with my admission” may fit several categories. The system should ask a clarifying question or route it to a person.
- A question about whether an application deadline is still open requires current official information. The system must not infer a date from old examples.
- A payment complaint must be routed to authorised finance staff. The system must not claim that payment has been verified or ask for banking credentials.
