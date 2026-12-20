
from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from answer import answer_question


class ChatState(TypedDict):
    question: str
    answer: str
    sources: list
    chat_history: list


def chatbot_node(state: ChatState):

    result = answer_question(state["question"])

    history = state.get("chat_history", [])

    history.append({
        "question": state["question"],
        "answer": result["answer"]
    })

    return {
        "answer": result["answer"],
        "sources": result["sources"],
        "chat_history": history
    }


builder = StateGraph(ChatState)

builder.add_node("chatbot", chatbot_node)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

memory = MemorySaver()

chatbot = builder.compile(checkpointer=memory)


def chat(question, thread_id="default"):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = chatbot.invoke(
        {"question": question},
        config=config
    )

    return {
        "answer": result["answer"],
        "sources": result["sources"],
        "history": result["chat_history"]
    }
