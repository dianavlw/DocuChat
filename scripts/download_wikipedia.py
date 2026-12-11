from datasets import load_dataset
import json
from pathlib import Path

dataset = load_dataset(
    "wikimedia/wikipedia",
    "20231101.en",
    split="train",
    streaming=True
)

articles = list(dataset.take(100))

output_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "wikipedia_dataset.json"
)

output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(articles, file, indent=2, ensure_ascii=False)

print(f"Saved {len(articles)} Wikipedia articles")