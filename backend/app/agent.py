from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import (
    PromptTemplate
)

from app.prompt import (
    SYSTEM_PROMPT
)

# =====================================
# LOAD OLLAMA MODEL
# =====================================

llm = Ollama(
    model="tinyllama"
)

# =====================================
# PROMPT TEMPLATE
# =====================================

template = """

{system_prompt}

Previous Conversation:
{chat_history}

User Question:
{question}

Answer:
"""

prompt = PromptTemplate(
    input_variables=[
        "system_prompt",
        "chat_history",
        "question"
    ],
    template=template
)

# =====================================
# GENERATE RESPONSE
# =====================================

def generate_response(
    question,
    chat_history
):

    chain = prompt | llm

    response = chain.invoke({

        "system_prompt":
        SYSTEM_PROMPT,

        "chat_history":
        "\n".join(chat_history),

        "question":
        question
    })

    return response