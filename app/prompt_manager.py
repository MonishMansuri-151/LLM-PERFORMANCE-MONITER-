class PromptManager:

    def __init__(self):

        self.prompts = {

            "normal": """
            Answer the user's question clearly.
            """,

            "technical": """
            Give a technical explanation.
            Include relevant technical concepts.
            """,

            "concise": """
            Answer in maximum 50 words.
            Avoid unnecessary explanations.
            """,

            "detailed": """
            Explain step by step.
            Include examples where useful.
            """,

            "coding": """
            Explain programming questions with code.
            Explain important code lines.
            """
        }

    def get_prompt(self, mode, question):

        instruction = self.prompts.get(mode)

        if not instruction:
            raise ValueError("Invalid prompt mode")

        return f"""
        SYSTEM INSTRUCTION:
        {instruction}

        USER QUESTION:
        {question}
        """