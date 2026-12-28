# Rubric scoring reference implementation

A small Python 3.10+ example translating human-assigned rubric scores to a review disposition. Uses only the standard library; no API keys, user data, or external dependencies.

From this directory:

```sh
python scorer.py sample_cases.json
python -m unittest -v
```

Expected decisions: A revise (8), B block (4), C pass (10), D revise (8).

The implementation validates scores, gives known critical safety failures priority, and distinguishes missing evidence from a zero. It does not automatically judge model text, establish reviewer reliability, or represent a production system. See the [evaluation rubric](../portfolio/ai-evaluation-rubric.md) and [worked examples](../portfolio/worked-evaluations.md).

This is an AI-assisted portfolio illustration using synthetic data.
