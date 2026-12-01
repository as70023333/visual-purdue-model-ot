# Visual Purdue Model & OT Asset Classifier

A clean, accessible, and visual reference guide to the Purdue Enterprise Reference Architecture (PERA) for Operational Technology (OT) security.

---

## Project Goal

To provide a quick, visually intuitive reference for IT/OT convergence, breaking down complex industrial network segmentation into bite-sized, actionable chunks.

Why is this important? 

| Feature           |  IT (Levels 4-5)                    |  OT (Levels 0-2)                                                |
| ----------------- | -------------------------------------- | ----------------------------------------------------------------- |
| **Top Priority**  | **Confidentiality** (Protect the data) | **Availability & Safety** (Keep it running, don't let it explode) |
| **Patching**      | Automated, frequent, mandatory.        | Rare, scheduled during months-long shutdowns.                     |
| **Downtime Cost** | Lost revenue, annoyed users.           | Physical damage, environmental disaster, loss of life.            |
| **Lifespan**      | 3–5 years.                             | 15–30 years (legacy hardware).                                    |
---

## Repository Structure

- **`mermaid-diagram.md`**: Native GitHub-rendered visual map of the Purdue Model
- **`/levels`**: Chunked, easy-to-read breakdowns of security rules per level
- **`/scripts/device_classifier.py`**: A lightweight Python tool to categorize mock OT assets

---

## How to Use

1. **View the Visual Diagram** directly in GitHub: [mermaid-diagram.md](mermaid-diagram.md)
2. **Read the Level Breakdowns** for quick security rules in the `/levels` folder
3. **Run the classifier script**:
   ```bash
   python scripts/device_classifier.py
