"""IMDB filmu atsauksmju sentimenta klasifikators.

Darba gaita (skat. ../RULES.md):
1. teksta attīrīšana;
2. bāzes modelis (vārdu skaits + Naive Bayes);
3. eksperimenti: TF-IDF, stop-vārdi, bigrammas, vārdnīcas izmērs, dažādi klasifikatori,
   parametra C izvēle uz validācijas kopas;
4. kļūdu analīze, grafiskā atskaite mapē atskaite/ un interaktīvā pārbaude.

Palaišana (no jebkuras mapes):
    python sentiment.py               visu uztrenē, uzzīmē atskaiti, tad interaktīvā pārbaude
    python sentiment.py --bez-dialoga  tikai trenēšana un atskaite
    python sentiment.py --dialogs      tikai interaktīvā pārbaude ar saglabāto modeli
"""

import argparse
import html
import os
import random
import re
import sys
import time

import joblib
import matplotlib

matplotlib.use("Agg")  # grafikus saglabājam failos, logus neveram

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, PrecisionRecallDisplay, RocCurveDisplay,
                             accuracy_score, f1_score)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC

HERE = os.path.dirname(os.path.abspath(__file__))
IMDB_DIR = os.path.dirname(HERE)
sys.path.insert(0, IMDB_DIR)
from load_data import get_imdb_data  # noqa: E402

REPORT_DIR = os.path.join(HERE, "atskaite")
MODEL_PATH = os.path.join(IMDB_DIR, "data", "paraugs_model.joblib")  # mape data/ Git netiek likta
SEED = 42
LABELS = ["negatīva", "pozitīva"]
GREEN, RED = "#2e9e4f", "#d1453b"


# ================================================================ 1. attīrīšana
TAG = re.compile(r"<[^>]+>")
SPACES = re.compile(r"\s+")


def clean(text):
    """HTML entītijas -> simboli, tagi (<br />) -> atstarpe, mazie burti, viena atstarpe."""
    text = html.unescape(text)
    text = TAG.sub(" ", text)
    return SPACES.sub(" ", text).strip().lower()


def show_samples(texts, labels, n=3):
    print("\n=== 1. Teksta attīrīšana: nejauši piemēri ===")
    for i in random.Random(SEED).sample(range(len(texts)), n):
        print(f"[{LABELS[labels[i]]}]")
        print("  pirms: ", texts[i][:200].replace("\n", " "))
        print("  pēc:   ", clean(texts[i])[:200])


# ================================================================ 2.–3. modeļi un eksperimenti
def logreg(C=1.0):
    return LogisticRegression(C=C, max_iter=1000, solver="liblinear")


# Vektorizācijas varianti. TfidfVectorizer: vārda biežums atsauksmē × cik rets tas ir visās atsauksmēs.
VECTORIZERS = {
    "count": lambda: CountVectorizer(),
    "tfidf": lambda: TfidfVectorizer(),
    "tfidf_stop": lambda: TfidfVectorizer(stop_words="english"),
    "bi_5k": lambda: TfidfVectorizer(ngram_range=(1, 2), max_features=5_000),
    "bi_20k": lambda: TfidfVectorizer(ngram_range=(1, 2), max_features=20_000),
    "bi_50k": lambda: TfidfVectorizer(ngram_range=(1, 2), max_features=50_000),
    "bi_all": lambda: TfidfVectorizer(ngram_range=(1, 2), min_df=2),
}

# (nosaukums, vektorizators, klasifikators). Secība sagrupēta pēc vektorizatora, lai katru rēķina vienreiz.
EXPERIMENTS = [
    ("Bāze: vārdu skaits + Naive Bayes", "count", MultinomialNB),
    ("TF-IDF + LogReg", "tfidf", logreg),
    ("TF-IDF + LogReg, bez stop-vārdiem", "tfidf_stop", logreg),
    ("+ bigrammas, 5 000 pazīmju", "bi_5k", logreg),
    ("+ bigrammas, 20 000 pazīmju", "bi_20k", logreg),
    ("+ bigrammas, 50 000 pazīmju", "bi_50k", logreg),
    ("+ bigrammas, visas (min_df=2)", "bi_all", logreg),
    ("bigrammas + Naive Bayes", "bi_all", MultinomialNB),
    ("bigrammas + LinearSVC", "bi_all", LinearSVC),
]


def tuned_vectorizer():
    # sublinear_tf: 10 reizes "bad" nav 10 reizes svarīgāk par vienu (log mērogs);
    # max_df: vārdi, kas ir >90% atsauksmju, neko neizšķir
    return TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_df=0.9, sublinear_tf=True)


def score(y_true, y_pred):
    return accuracy_score(y_true, y_pred), f1_score(y_true, y_pred)


def run_experiments(train_x, train_y, test_x, test_y):
    print("\n=== 2.–3. Bāzes modelis un eksperimenti (rezultāts uz testa kopas) ===")
    print(f"{'Eksperiments':40} {'Accuracy':>9} {'F1':>7} {'pazīmes':>9} {'laiks':>6}")
    results = []
    current, x_tr, x_te = None, None, None
    for name, vec_name, make_clf in EXPERIMENTS:
        start = time.time()
        if vec_name != current:
            vec = VECTORIZERS[vec_name]()
            x_tr = vec.fit_transform(train_x)
            x_te = vec.transform(test_x)
            current = vec_name
        clf = make_clf()
        clf.fit(x_tr, train_y)
        acc, f1 = score(test_y, clf.predict(x_te))
        results.append({"name": name, "accuracy": acc, "f1": f1, "features": x_tr.shape[1]})
        print(f"{name:40} {acc:9.4f} {f1:7.4f} {x_tr.shape[1]:9,} {time.time() - start:5.0f}s")
    return results


def tune_and_train(train_x, train_y):
    """C izvēlas uz validācijas daļas no treniņa kopas (testa kopu parametru izvēlē neizmantojam)."""
    print("\n--- Parametra C izvēle (80% treniņa / 20% validācija) ---")
    part_x, val_x, part_y, val_y = train_test_split(train_x, train_y, test_size=0.2,
                                                    random_state=SEED, stratify=train_y)
    vec = tuned_vectorizer()
    x_part = vec.fit_transform(part_x)
    x_val = vec.transform(val_x)
    best_c, best_acc = None, -1.0
    for c in (0.3, 1, 3, 10, 30, 100):
        acc = accuracy_score(val_y, logreg(c).fit(x_part, part_y).predict(x_val))
        print(f"  C={c:<5} validācijas accuracy {acc:.4f}")
        if acc > best_acc:
            best_c, best_acc = c, acc
    print(f"  izvēlēts C={best_c}")
    model = make_pipeline(tuned_vectorizer(), logreg(best_c))
    model.fit(train_x, train_y)
    return model, best_c


# ================================================================ skaidrojums
_names_cache = {}


def feature_names(model):
    key = id(model)
    if key not in _names_cache:
        _names_cache[key] = model[0].get_feature_names_out()
    return _names_cache[key]


def contributions(model, cleaned_text):
    """Katras atsauksmē esošās pazīmes ieguldījums lēmumā: tf-idf vērtība × modeļa svars."""
    x = model[0].transform([cleaned_text]).tocoo()
    coef = model[-1].coef_[0]
    names = feature_names(model)
    items = [(names[j], v * coef[j]) for j, v in zip(x.col, x.data)]
    return sorted(items, key=lambda t: abs(t[1]), reverse=True)


def format_contrib(items, k):
    return ", ".join(f"{w} ({c:+.2f})" for w, c in items[:k])


# ================================================================ 4. kļūdu analīze
def worst_errors(test_raw, test_y, proba, n=3):
    pred = (proba >= 0.5).astype(int)
    wrong = np.flatnonzero(pred != np.asarray(test_y))
    return wrong[np.argsort(-np.abs(proba[wrong] - 0.5))][:n]


def report_errors(model, test_raw, test_clean, test_y, proba, idx):
    print("\n=== 4. Pārliecinātākās kļūdas ===")
    lines = ["# Pārliecinātākās modeļa kļūdas", ""]
    for nr, i in enumerate(idx, start=1):
        p = proba[i]
        head = (f"{nr}. Patiesībā {LABELS[test_y[i]]}, modelis: {LABELS[int(p >= 0.5)]} "
                f"(pozitīvas varbūtība {p:.1%})")
        top = format_contrib(contributions(model, test_clean[i]), 8)
        text = clean(test_raw[i])
        print(head)
        print("   ", text[:300], "...")
        print("    ietekmīgākās pazīmes:", top)
        lines += [f"## {head}", "", f"> {text}", "", f"Ietekmīgākās pazīmes: {top}", ""]
    with open(os.path.join(REPORT_DIR, "kludas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


# ================================================================ grafiskā atskaite
def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(REPORT_DIR, name), dpi=130)
    plt.close(fig)
    print("  saglabāts atskaite/" + name)


def plot_top_words(model, n=15):
    coef = model[-1].coef_[0]
    names = feature_names(model)
    order = np.argsort(coef)
    idx = np.concatenate([order[:n], order[-n:]])      # n negatīvākie, tad n pozitīvākie
    fig, ax = plt.subplots(figsize=(8, 9))
    ax.barh(range(2 * n), coef[idx], color=[RED] * n + [GREEN] * n)
    ax.set_yticks(range(2 * n), names[idx])
    ax.axvline(0, color="#444", lw=0.8)
    ax.set_xlabel("svars modelī (← negatīva   pozitīva →)")
    ax.set_title(f"{n} vārdi / frāzes, kas visvairāk norāda uz katru sentimentu")
    save(fig, "1_top_vardi.png")


def plot_confusion(test_y, pred):
    fig, ax = plt.subplots(figsize=(5, 4.5))
    ConfusionMatrixDisplay.from_predictions(test_y, pred, display_labels=LABELS, cmap="Blues",
                                            values_format=",", ax=ax, colorbar=False)
    ax.set_xlabel("modeļa prognoze")
    ax.set_ylabel("patiesā klase")
    ax.set_title("Kļūdu matrica (testa kopa, 25 000)")
    save(fig, "2_kludu_matrica.png")


def plot_experiments(results):
    names = [r["name"] for r in results]
    acc = np.array([r["accuracy"] for r in results])
    f1 = np.array([r["f1"] for r in results])
    y = np.arange(len(results))
    fig, ax = plt.subplots(figsize=(9, 0.55 * len(results) + 1.5))
    ax.barh(y - 0.2, acc, 0.4, label="Accuracy", color="#3b7dd8")
    ax.barh(y + 0.2, f1, 0.4, label="F1", color="#9bbcea")
    for yi, a in zip(y, acc):
        ax.text(a + 0.001, yi - 0.2, f"{a:.2%}", va="center", fontsize=8)
    ax.set_yticks(y, names)
    ax.invert_yaxis()
    lo = min(acc.min(), f1.min())
    ax.set_xlim(lo - 0.01, max(acc.max(), f1.max()) + 0.015)
    ax.axvline(0.9, color="#888", ls="--", lw=0.8)
    ax.set_title("Eksperimentu salīdzinājums (testa kopa)")
    ax.legend(loc="upper right")
    save(fig, "3_eksperimenti.png")


def plot_confidence(test_y, proba):
    correct = (proba >= 0.5) == np.asarray(test_y).astype(bool)
    fig, ax = plt.subplots(figsize=(7, 4))
    bins = np.linspace(0, 1, 21)
    ax.hist([proba[correct], proba[~correct]], bins=bins, stacked=True,
            color=["#9bbcea", RED], label=["pareizi", "kļūdaini"])
    ax.set_xlabel("modeļa prognozētā varbūtība, ka atsauksme ir pozitīva")
    ax.set_ylabel("atsauksmju skaits")
    ax.set_title("Pārliecības sadalījums")
    ax.legend()
    save(fig, "4_parliecība.png")


def plot_roc_pr(test_y, proba):
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4.5))
    RocCurveDisplay.from_predictions(test_y, proba, ax=a1, name="LogReg")
    a1.plot([0, 1], [0, 1], ls="--", color="#999")
    a1.set_title("ROC līkne")
    PrecisionRecallDisplay.from_predictions(test_y, proba, ax=a2, name="LogReg")
    a2.set_title("Precision-Recall līkne")
    save(fig, "5_roc_pr.png")


def plot_length(test_raw, test_y, proba):
    df = pd.DataFrame({"words": [len(t.split()) for t in test_raw], "label": test_y,
                       "correct": (proba >= 0.5) == np.asarray(test_y).astype(bool)})
    df["bin"] = pd.qcut(df["words"], 5)
    g = df.groupby("bin", observed=True).agg(neg=("label", lambda s: 1 - s.mean()),
                                             acc=("correct", "mean"))
    labels = [f"{int(b.left) + 1}–{int(b.right)}" for b in g.index]
    x = np.arange(len(g))
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(x - 0.2, g["neg"], 0.4, label="negatīvo daļa", color=RED)
    ax.bar(x + 0.2, g["acc"], 0.4, label="modeļa accuracy", color="#3b7dd8")
    for xi, (n, a) in enumerate(zip(g["neg"], g["acc"])):
        ax.text(xi - 0.2, n + 0.01, f"{n:.0%}", ha="center", fontsize=8)
        ax.text(xi + 0.2, a + 0.01, f"{a:.1%}", ha="center", fontsize=8)
    ax.set_xticks(x, labels)
    ax.set_xlabel("atsauksmes garums vārdos (5 vienādi lielas grupas)")
    ax.set_ylim(0, 1.25)
    ax.set_title("Vai atsauksmes garums ietekmē sentimentu un precizitāti?")
    ax.legend(loc="upper center", ncol=2)
    save(fig, "6_garums.png")


def write_xray(model, test_raw, test_y, proba, error_idx):
    """HTML ar atsauksmēm, kur katrs vārds iekrāsots pēc tā svara modelī."""
    coef = model[-1].coef_[0]
    vocab = model[0].vocabulary_
    scale = np.percentile(np.abs(coef), 99.5)
    token = re.compile(r"(?u)\b\w\w+\b")   # tas pats, ko lieto TfidfVectorizer

    # 2 pareizi atpazītas īsas atsauksmes (viena pozitīva, viena negatīva) + pārliecinātākās kļūdas
    rng = random.Random(SEED)
    chosen = []
    for label in (1, 0):
        pool = [i for i in range(len(test_raw)) if test_y[i] == label
                and int(proba[i] >= 0.5) == label and len(test_raw[i].split()) < 120]
        chosen.append(rng.choice(pool))
    chosen += list(error_idx)

    def paint(text):
        out, pos = [], 0
        for m in token.finditer(text):
            out.append(html.escape(text[pos:m.start()]))
            w = coef[vocab[m.group()]] if m.group() in vocab else 0.0
            a = min(1.0, abs(w) / scale)
            rgb = "46,158,79" if w > 0 else "209,69,59"
            out.append(f'<span style="background:rgba({rgb},{a:.2f})" title="{w:+.2f}">'
                       f"{html.escape(m.group())}</span>")
            pos = m.end()
        out.append(html.escape(text[pos:]))
        return "".join(out)

    parts = []
    for i in chosen:
        p = proba[i]
        ok = int(p >= 0.5) == test_y[i]
        parts.append(
            f'<div class="card"><div class="head {"ok" if ok else "bad"}">'
            f"Patiesībā: <b>{LABELS[test_y[i]]}</b> · modelis: <b>{LABELS[int(p >= 0.5)]}</b> "
            f"· pozitīvas varbūtība {p:.1%} · {'pareizi' if ok else 'KĻŪDA'}</div>"
            f"<p>{paint(clean(test_raw[i]))}</p></div>")

    page = f"""<!DOCTYPE html>
<html lang="lv"><head><meta charset="utf-8"><title>Teksta rentgens</title>
<style>
body {{ font-family: Segoe UI, sans-serif; max-width: 860px; margin: 2em auto; line-height: 1.7; color: #222; }}
.card {{ border: 1px solid #ddd; border-radius: 8px; margin: 1.2em 0; overflow: hidden; }}
.head {{ padding: .5em 1em; font-size: .9em; }}
.ok {{ background: #eef6ee; }} .bad {{ background: #fbeceb; }}
p {{ padding: 0 1em; }} span {{ border-radius: 3px; padding: 0 1px; }}
</style></head><body>
<h1>Teksta rentgens</h1>
<p>Katrs vārds iekrāsots pēc tā svara modelī: <span style="background:rgba(46,158,79,.8)">zaļš</span>
— norāda uz pozitīvu, <span style="background:rgba(209,69,59,.8)">sarkans</span> — uz negatīvu.
Jo spilgtāks, jo lielāks svars (svars redzams, uzvedot peli). Iekrāsoti tikai atsevišķi vārdi;
modelis vērā ņem arī divu vārdu frāzes, piem., <i>not good</i>. Pirmās divas atsauksmes modelis atpazina
pareizi, pārējās ir tās, kurās tas kļūdījās ar vislielāko pārliecību.</p>
{"".join(parts)}
</body></html>"""
    with open(os.path.join(REPORT_DIR, "rentgens.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("  saglabāts atskaite/rentgens.html")


def write_results(results):
    lines = ["# Eksperimentu rezultāti (testa kopa, 25 000 atsauksmju)", "",
             "| Eksperiments | Accuracy | F1 | Pazīmju skaits |", "|---|---:|---:|---:|"]
    lines += [f"| {r['name']} | {r['accuracy']:.2%} | {r['f1']:.2%} | {r['features']:,} |"
              for r in results]
    with open(os.path.join(REPORT_DIR, "rezultati.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


# ================================================================ interaktīvā pārbaude
def interactive(model):
    print("\n=== Interaktīvā pārbaude ===")
    print("Ieraksti atsauksmi angliski un spied Enter (tukša rinda — beigt).")
    while True:
        try:
            text = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            break
        cleaned = clean(text)
        p = model.predict_proba([cleaned])[0][1]
        label = "POZITĪVA" if p >= 0.5 else "NEGATĪVA"
        print(f"  {label}, pārliecība {max(p, 1 - p):.1%}")
        items = contributions(model, cleaned)
        if items:
            print("  ietekmīgākie vārdi:", format_contrib(items, 6))
        else:
            print("  modelis neatpazina nevienu vārdu, tāpēc tas ir minējums")


# ================================================================ galvenā programma
def train_and_report():
    os.makedirs(REPORT_DIR, exist_ok=True)
    train_raw, train_y, test_raw, test_y = get_imdb_data()
    show_samples(train_raw, train_y)

    train_x = [clean(t) for t in train_raw]
    test_x = [clean(t) for t in test_raw]

    results = run_experiments(train_x, train_y, test_x, test_y)
    model, best_c = tune_and_train(train_x, train_y)
    proba = model.predict_proba(test_x)[:, 1]
    pred = (proba >= 0.5).astype(int)
    acc, f1 = score(test_y, pred)
    results.append({"name": f"Uzlabots: sublinear TF-IDF, max_df, C={best_c}", "accuracy": acc,
                    "f1": f1, "features": len(feature_names(model))})
    print(f"\nGALA MODELIS: accuracy {acc:.4f}, F1 {f1:.4f}")
    print("Mērķis (accuracy >= 90%) " + ("sasniegts." if acc >= 0.9 else "NAV sasniegts!"))

    joblib.dump(model, MODEL_PATH)
    print("Modelis saglabāts:", MODEL_PATH)

    errors = worst_errors(test_raw, test_y, proba)
    report_errors(model, test_raw, test_x, test_y, proba, errors)

    print("\n=== Grafiskā atskaite ===")
    plot_top_words(model)
    plot_confusion(test_y, pred)
    plot_experiments(results)
    plot_confidence(test_y, proba)
    plot_roc_pr(test_y, proba)
    plot_length(test_raw, test_y, proba)
    write_xray(model, test_raw, test_y, proba, errors)
    write_results(results)
    return model


def main():
    sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(description="IMDB sentimenta klasifikators")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--bez-dialoga", action="store_true", help="netaisīt interaktīvo pārbaudi")
    group.add_argument("--dialogs", action="store_true", help="tikai interaktīvā pārbaude")
    args = parser.parse_args()

    if args.dialogs and os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        model = train_and_report()
    if not args.bez_dialoga:
        interactive(model)


if __name__ == "__main__":
    main()
