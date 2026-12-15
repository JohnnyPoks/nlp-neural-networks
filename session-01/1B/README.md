# Project 1B — University Admissions Enquiry Pipeline

A design and feasibility study for a bilingual enquiry classification and routing system for the University of Buea admissions service.

## Files

- `notebook.ipynb` — dataset checks, descriptive summaries and the four-stage pipeline design.
- `project_1b_reconstructed_enquiries.csv` — 30 illustrative English and French enquiries.
- `pipeline_design.md` — design of the proposed workflow.
- `report.md` — concise project report and feasibility verdict.

## Run in Google Colab

1. Open `notebook.ipynb` in Google Colab.
2. Upload `project_1b_reconstructed_enquiries.csv` to the Colab session, or open the notebook from this folder and make the CSV available in the same working directory.
3. Run all cells from top to bottom.

The notebook installs the pinned pandas version. No model is trained or evaluated for Project 1B.

## Data provenance and limitations

The 30 messages are reconstructed examples informed by publicly available University of Buea admissions information. They are not genuine student enquiries and were not collected from the Admissions Office. No staff interview has been conducted. The sample demonstrates the design only; it cannot establish actual enquiry frequencies, office workload or model performance.

Before any real deployment, the University must approve the system, data access, privacy and retention arrangements. Staff must verify admission decisions, payments and current deadlines.
