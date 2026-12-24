"""Week 12: Apply and verify release v0.2 default generation settings."""
import json
from pathlib import Path
from evalkit import generate, label, load_golden, load_model

# Load v0.2 default config (fallback to greedy if file not found)
try:
    config_path = Path(__file__).resolve().parent / "v02_config.json"
    with config_path.open("r", encoding="utf-8") as f:
        config = json.load(f)
    V02_DEFAULT = config["default_generation"]
except FileNotFoundError:
    V02_DEFAULT = {"greedy": True}

print(f"Running Release v0.2 verification with settings: {V02_DEFAULT}")

tok, model = load_model()
questions = load_golden()[:5]  # Quick check; remove [:5] to run the full golden set

results = []
for q in questions:
    ans = generate(tok, model, q["question"], V02_DEFAULT, seed=0)
    lbl = label(q, ans)
    words = len(ans.split())
    results.append({"id": q["id"], "label": lbl, "words": words})
    print(f"{q['id']:<8} | {lbl:<18} | words={words:>3} | {ans[:80]}")

passed = sum(1 for r in results if r["label"] == "correct")
print(f"\nRelease v0.2 check: {passed}/{len(results)} passed ({passed / len(results) * 100:.0f}%)")