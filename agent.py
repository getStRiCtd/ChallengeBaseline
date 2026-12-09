from langchain.agents import create_agent
from langchain.agents.middleware import ModelCallLimitMiddleware


def build_agent(model, tools):
    return create_agent(
        model=model,
        tools=tools,
        system_prompt=(
            "Ответь на вопрос с помощью доступных инструментов. "
            "Используй результаты вызовов для выбора следующих действий. "
            "Верни один короткий ответ без пояснений в формате вопроса."
        ),
        middleware=[ModelCallLimitMiddleware(run_limit=10, exit_behavior="end")],
    )
