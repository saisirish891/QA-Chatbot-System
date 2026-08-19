import json
import re

class KnowledgeQA:
    def __init__(self, path):
        with open(path, encoding="utf-8") as f:
            self.data = json.load(f)
        self.facts = self.data["facts"]

    def answer(self, question):
        q = question.lower()

        best = None
        for fact in self.facts:
            aliases = [x.lower() for x in fact.get("question_patterns", [])]
            if any(self.similar(q, a) for a in aliases):
                best = fact
                break

        if best is None:
            for fact in self.facts:
                subject = fact["subject"].lower()
                relation = fact["relation"].lower()
                if subject in q or relation in q:
                    best = fact
                    break

        if best:
            return {
                "answer": best["object"],
                "confidence": 0.95,
                "subject": best["subject"],
                "relation": best["relation"],
                "object": best["object"]
            }

        return {
            "answer": "I could not find that fact in the knowledge base.",
            "confidence": 0.0,
            "subject": "",
            "relation": "",
            "object": ""
        }

    def similar(self, q, pattern):
        qwords = set(re.findall(r"[a-zA-Z0-9]+", q))
        pwords = set(re.findall(r"[a-zA-Z0-9]+", pattern))
        return bool(pwords) and len(qwords & pwords) / len(pwords) >= 0.55
