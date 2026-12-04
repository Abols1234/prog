# IMDB sentiment classifier

## Install and run

Python 3.10+ is recommended. From this folder, install the packages and run the complete workflow:

```powershell
python -m pip install -r requirements.txt
python imdb_project.py
```

The first run downloads the Stanford IMDB dataset via the repository's `imdb/load_data.py` and caches it at `imdb/data/imdb.parquet` (the repository ignores that dataset file). It then prints five cleaned training examples, runs the baseline and model experiments, trains the final probability model, and creates the report files.

To classify your own English review after training:

```powershell
python imdb_project.py --interactive-only
```

Or append `--interactive` to the training command to start the prompt after the report is generated.

## Outputs

- `report.md` — results and explanations of the experiments.
- `training_samples.txt` — five random training examples before and after preprocessing.
- `imdb_model.joblib` — final TF-IDF and Logistic Regression model for interactive predictions.
- `report/1_feature_importance.png` — 15 positive and 15 negative feature weights.
- `report/2_confusion_matrix.png` — test-set confusion matrix.
- `report/3_experiment_comparison.png` — Accuracy and F1 comparison.
- `report/4_confidence_histogram.png` and `report/5_roc_precision_recall.png` — additional diagnostics.
- `report/errors.txt` — three most confident incorrect predictions with review-specific explanations.
- `report/word_highlighting.html` — examples with influential individual words highlighted.

The dataset is not copied into this folder or committed to Git. All project code, model output and generated reports are kept under `imdb/Daniels/`.
