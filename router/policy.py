"""Shared feature ordering, probability calibration and routing policy."""
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np

DOMAINS = ("hotpot", "twowiki", "triviaqa", "drop", "musique")
COUNTS = (0, 1, 2, 4, 8)
TEMPERATURES = (0.5, 0.75, 1.0, 1.5, 2.0)
CLASSIFIER = dict(max_iter=100, learning_rate=0.05, max_depth=3, max_leaf_nodes=7,
                  min_samples_leaf=20, l2_regularization=1.0, early_stopping=False, random_state=42)


def read_gzip(path, sha256):
    from io import BytesIO
    payload = Path(path).read_bytes()
    if hashlib.sha256(payload).hexdigest() != sha256:
        raise ValueError(f"Unexpected SHA-256 for {path}")
    with gzip.GzipFile(fileobj=BytesIO(payload)) as compressed:
        return json.load(compressed)


def features(row, checks):
    """The first vector has five surface features; subsequent vectors hold verifier prefixes."""
    prefix = COUNTS.index(checks)
    return row[0] if checks == 0 else row[0] + row[prefix]


def calibrated(probabilities, temperature):
    if temperature <= 0:
        raise ValueError("temperature must be positive")
    scaled = np.maximum(probabilities, 1e-15) ** (1 / temperature)
    return scaled / scaled.sum(axis=1, keepdims=True)


def choose_temperature(probabilities, labels):
    labels = np.asarray(labels, dtype=int)
    def key(temperature):
        predicted = calibrated(probabilities, temperature)
        loss = -np.log(predicted[np.arange(len(labels)), labels]).mean()
        return loss, abs(1 - temperature), temperature
    return min(TEMPERATURES, key=key)


def net_gain(model, matrix, temperature):
    """Class index = 2 * local_correct + cloud_correct."""
    if list(model.classes_) != [0, 1, 2, 3]:
        raise ValueError("The fitted classifier must contain all four outcome classes")
    probabilities = calibrated(model.predict_proba(matrix), temperature)
    return probabilities[:, 1] - probabilities[:, 2]


def select(gains, budget, confidence=None):
    """Use input index as the stable ID tie-breaker. Panels retain the original ID order."""
    gains = np.asarray(gains, dtype=float)
    if gains.ndim != 1 or not np.isfinite(gains).all() or not 0 <= budget <= gains.size:
        raise ValueError("Invalid gains or panel budget")
    positions = np.arange(gains.size)
    if confidence is None:
        order = np.lexsort((positions, -gains))
    else:
        confidence = np.asarray(confidence, dtype=float)
        if confidence.shape != gains.shape or not np.isfinite(confidence).all():
            raise ValueError("Confidence must be finite and aligned with the gains")
        order = np.lexsort((positions, -gains, confidence))
    return order[:budget].tolist()
