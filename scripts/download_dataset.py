from datasets import load_dataset
from pathlib import Path
import json

dataset = load_dataset(
    "rajpurkar/squad",
    split="validation",
    streaming=True
)

examples = list(dataset.take(100))

data_dir = Path(__file__).resolve().parent.parent / "data"
data_dir.mkdir(exist_ok=True)

file_path = data_dir / "squad_dataset.json"

with open(file_path, "w", encoding="utf-8") as file:
    json.dump(examples, file, indent=4, ensure_ascii=False)

print(f"Downloaded {len(examples)} examples.")
print(f"Saved to: {file_path}")