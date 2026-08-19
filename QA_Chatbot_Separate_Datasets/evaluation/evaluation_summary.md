# Evaluation Summary

## IR-Based Factoid QA

The IR module is evaluated against the questions in `data/ir_factoid_dataset.json`.

Metric:
- Exact Match Accuracy

## Knowledge-Based QA

The knowledge module is evaluated against the questions in `data/knowledge_base.json`.

Metric:
- Exact Match Accuracy

## Overall

The Streamlit Evaluation tab displays:
- IR accuracy
- Knowledge-base accuracy
- Overall accuracy
- Individual predicted and expected answers

## Limitations

This is a small educational dataset. The retrieval and extraction methods are lightweight and work best for the included domain. For a larger project, TF-IDF/BM25, spaCy, sentence-transformers, or a Hugging Face QA model can replace the lightweight retrieval/extraction layer.

## Conclusion

The prototype meets the assignment requirements by keeping IR-based QA and knowledge-based QA as separate components and datasets while integrating them through one Streamlit frontend and a simple dialogue manager.
