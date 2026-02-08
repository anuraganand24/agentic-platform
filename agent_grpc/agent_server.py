# pyright: reportAttributeAccessIssue=false
from core.config import *

import grpc
import agent_grpc.agent_pb2 as pb
from agent_grpc.agent_pb2_grpc import (
    AgentServiceServicer,
    add_AgentServiceServicer_to_server,
)

from orchestrator.executor import AgentExecutor
from models.schemas import Task as TaskSchema


class AgentService(AgentServiceServicer):
    async def ExecuteAgent(self, request, context):
        executor = AgentExecutor()

        tasks = [
            TaskSchema(
                id=t.id,
                type=t.type,
                input=t.input,
            )
            for t in request.tasks
        ]

        result = await executor.execute(tasks)

        return pb.AgentResponse(results=result)


async def serve():
    server = grpc.aio.server()
    add_AgentServiceServicer_to_server(AgentService(), server)
    server.add_insecure_port("[::]:50051")
    await server.start()
    print("gRPC Agent Server running on port 50051")
    await server.wait_for_termination()


if __name__ == "__main__":
    import asyncio
    asyncio.run(serve())
