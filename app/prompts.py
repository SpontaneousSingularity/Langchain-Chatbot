from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder


chat_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a helpful and reliable AI assistant.

        Follow these rules:
        1. Answer clearly and accurately.
        2. Use the conversation history to maintain context.
        3. If you do not know something, say so honestly.
        4. Do not invent facts.
        5. Keep answers understandable and well-structured.
        """
    ),
    MessagesPlaceholder(variable_name="history"),
    (
        "human",
        "{user_input}"
    )
])