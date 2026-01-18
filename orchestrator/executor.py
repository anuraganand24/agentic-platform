from typing import Dict
from orchestrator.task_graph import topological_sort
from llm.openai_client import OpenAIClient
from models.schemas import Task
from kb.search import search_knowledge


class AgentExecutor:
    def __init__(self):
        self.llm = OpenAIClient()

    async def execute(self, tasks: list[Task]) -> Dict[str, str]:
        ordered_tasks = topological_sort(tasks)
        context: Dict[str, str] = {}

        for task in ordered_tasks:
            if task.type != "llm":
                context[task.id] = f"Unsupported task type: {task.type}"
                continue

            kb_context = ""

            # 🔥 RAG only when explicitly requested
            if "{kb}" in task.input:
                # Use a cleaner retrieval query
                retrieval_query = task.input.replace("{kb}", "")
                docs = await search_knowledge(retrieval_query)
                kb_context = "\n".join(docs)

            prompt = task.input.format(
                **context,
                kb=kb_context
            )

            output = await self.llm.generate(prompt)
            context[task.id] = output

        return context
