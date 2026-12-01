# Visual Purdue Model & OT Asset Classifier

A clean, accessible, and visual reference guide to the Purdue Enterprise Reference Architecture (PERA) for Operational Technology (OT) security.

---

## Project Goal

To provide a quick, visually intuitive reference for IT/OT convergence, breaking down complex industrial network segmentation into bite-sized, actionable chunks.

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
