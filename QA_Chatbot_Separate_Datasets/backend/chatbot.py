class SimpleChatbot:
    def __init__(self, ir, kb):
        self.ir = ir
        self.kb = kb
        self.name = None
        self.last_question = None
        self.messages = [
            {"role": "assistant",
             "content": "Hello! Ask me about Python, AI, India, Google, Bengaluru, or general facts."}
        ]

    def respond(self, message):
        text = message.strip()
        low = text.lower()

        if low in {"hi", "hello", "hey"}:
            return "Hello! How can I help you?"
        if low.startswith("my name is "):
            self.name = text[11:].strip()
            return f"Nice to meet you, {self.name}."
        if "what is my name" in low:
            return f"Your name is {self.name}." if self.name else "You haven't told me your name yet."
        if "previous question" in low or "what did i ask" in low:
            return f"Your previous question was: {self.last_question}" if self.last_question else "You have not asked a question yet."
        if "thank" in low:
            return "You're welcome!"
        if low in {"bye", "goodbye"}:
            return "Goodbye! Have a great day."

        self.last_question = text
        kb_result = self.kb.answer(text)
        if kb_result["confidence"] > 0:
            return kb_result["answer"]

        return self.ir.answer(text)["answer"]
