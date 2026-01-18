# pyright: reportAttributeAccessIssue=false
from core.config import *

import grpc
import agent_grpc.agent_pb2 as pb
from agent_grpc.agent_pb2_grpc import AgentServiceStub


async def execute_agent_via_grpc(tasks):
    async with grpc.aio.insecure_channel("localhost:50051") as channel:
        stub = AgentServiceStub(channel)

        grpc_tasks = [
            pb.AgentTask(
                id=t.id,
                type=t.type,
                input=t.input,
            )
            for t in tasks
        ]

        request = pb.AgentRequest(tasks=grpc_tasks)
        response = await stub.ExecuteAgent(request)

        return response.results
