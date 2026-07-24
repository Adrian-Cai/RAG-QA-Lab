from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EVAL_FILE = ROOT / "eval" / "rag_eval_set.csv"

def main():
    errors = []
    doc_names = {p.name for p in DOCS.glob("*.txt")}

    if not doc_names:
        errors.append("docs 目录中没有 txt 文档")

    seen_ids = set()
    with EVAL_FILE.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        case_id = row["case_id"].strip()
        if case_id in seen_ids:
            errors.append(f"重复用例ID：{case_id}")
        seen_ids.add(case_id)

        expected_sources = [
            x.strip() for x in row["expected_sources"].split("|") if x.strip()
        ]
        for source in expected_sources:
            if source not in doc_names:
                errors.append(
                    f"{case_id} 引用了不存在的当前文档：{source}"
                )

    if errors:
        print("数据集校验失败：")
        for error in errors:
            print(f"- {error}")
        sys.exit(1)

    print(f"数据集校验通过：{len(doc_names)} 份知识文档，{len(rows)} 条评测用例。")

if __name__ == "__main__":
    main()
