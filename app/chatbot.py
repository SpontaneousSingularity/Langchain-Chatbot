from app.llm import llm
from app.prompts import chat_prompt

from langchain_core.messages import HumanMessage, AIMessage


conversation_history = []

chain = chat_prompt | llm


def get_response(user_message: str) -> str:
    response = chain.invoke({
        "history": conversation_history,
        "user_input": user_message
    })

    if isinstance(response.content, list):
        bot_response = "".join(
            item.get("text", "")
            for item in response.content
            if isinstance(item, dict)
        )
    else:
        bot_response = response.content

    conversation_history.append(
        HumanMessage(content=user_message)
    )

    conversation_history.append(
        AIMessage(content=bot_response)
    )

    return bot_response


def reset_conversation():
    conversation_history.clear()