# Fuzzy Graph-Based SVO Structure Inference

This project implements a lightweight and interpretable NLP system for inferring Subject–Verb–Object (SVO) sentence structure from unordered word inputs.

## Example

Input:

```text
dog eat food apple ball

Inferred structure:

dog / eat / food

Generated sentence:

The dog eats food.
Features
Fuzzy role membership scoring
Subject–verb and verb–object compatibility estimation
Weighted log-linear scoring
Global SVO structure search
Directed fuzzy graph construction
Sentence generation
Baseline comparison
Noise robustness evaluation
Ablation study
Installation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
Run Demo
python main.py dog eat food

With distractors:

python main.py dog eat food apple ball
Run Evaluation
python evaluate.py
Project Structure
├── data/
│   └── svo_dataset.csv
├── main.py
├── generate_dataset.py
├── load_data.py
├── fuzzy_scores.py
├── structure_search.py
├── build_graph.py
├── generate_sentence.py
├── baseline.py
├── evaluate.py
├── requirements.txt
└── README.md
Author

Siya Attarde
