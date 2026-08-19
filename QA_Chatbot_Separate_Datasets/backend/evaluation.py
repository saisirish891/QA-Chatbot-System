import pandas as pd

def norm(x):
    return " ".join(str(x).lower().strip().split())

def evaluate_all(ir, kb):
    ir_rows = []
    ir_correct = 0
    for item in ir.data["evaluation"]:
        r = ir.answer(item["question"])
        ok = norm(r["answer"]) == norm(item["answer"])
        ir_correct += int(ok)
        ir_rows.append({
            "question": item["question"],
            "expected": item["answer"],
            "predicted": r["answer"],
            "correct": ok
        })

    kb_rows = []
    kb_correct = 0
    for item in kb.data["evaluation"]:
        r = kb.answer(item["question"])
        ok = norm(r["answer"]) == norm(item["answer"])
        kb_correct += int(ok)
        kb_rows.append({
            "question": item["question"],
            "expected": item["answer"],
            "predicted": r["answer"],
            "correct": ok
        })

    ir_acc = ir_correct / len(ir_rows)
    kb_acc = kb_correct / len(kb_rows)
    total = len(ir_rows) + len(kb_rows)
    overall = (ir_correct + kb_correct) / total

    return {
        "ir_exact_match": ir_acc,
        "kb_exact_match": kb_acc,
        "overall_accuracy": overall,
        "ir_details": pd.DataFrame(ir_rows),
        "kb_details": pd.DataFrame(kb_rows)
    }
