# from autogen_agentchat.agents import CodeExecutorAgent
# import asyncio
# from autogen_agentchat.messages import TextMessage
# from autogen_core import CancellationToken
# from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
# import os

# # Create a simple class for approval result
# class ApprovalResult:
#     def __init__(self, approved: bool, feedback: str = ""):
#         self.approved = approved
#         self.feedback = feedback

# def approval_func(code: str) -> ApprovalResult:
#     """Simple approval function that asks for user confirmation"""
#     print("\n" + "="*50)
#     print("CODE TO BE EXECUTED:")
#     print("="*50)
#     print(code)
#     print("="*50)
#     response = input("Approve execution? (yes/no): ").lower()
#     approved = response in ['yes', 'y']
    
#     return ApprovalResult(
#         approved=approved,
#         feedback="Code approved by user" if approved else "Code rejected by user"
#     )

# def getCodeExecutorAgent(code_executor):
#     code_executor_agent = CodeExecutorAgent(
#         name='CodeExecutor',
#         approval_func=approval_func,
#         code_executor=code_executor
#     )
#     return code_executor_agent

# async def main():
#     # Set Docker host for macOS Docker Desktop
#     docker_socket = os.path.expanduser('~/.docker/run/docker.sock')
#     os.environ['DOCKER_HOST'] = f'unix://{docker_socket}'
    
#     print(f"Using Docker socket: {docker_socket}")
    
#     docker = DockerCommandLineCodeExecutor(
#         work_dir='temp',
#         timeout=120
#     )
    
#     code_executor_agent = getCodeExecutorAgent(docker)
    
#     task = TextMessage(
#         content=''' Here is the Python Code which You have to run.
# ```python
# print('Hello Wooooooooorld')
# ```        
# ''',
#         source='User'
#     )
    
#     try:
#         await docker.start()
#         res = await code_executor_agent.on_messages(
#             messages=[task],
#             cancellation_token=CancellationToken()
#         )
#         print('result is:', res)
#     except Exception as e:
#         print(f"Error: {e}")
#         import traceback
#         traceback.print_exc()
#     finally:
#         await docker.stop()

# if __name__ == '__main__':
#     asyncio.run(main())

# https://microsoft.github.io/autogen/stable/reference/python/autogen_agentchat.agents.html#autogen_agentchat.agents.CodeExecutorAgent

from autogen_agentchat.agents import CodeExecutorAgent
import asyncio
from autogen_agentchat.messages import TextMessage
from autogen_core import CancellationToken
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor


def getCodeExecutorAgent(code_executor):

    code_executor_agent = CodeExecutorAgent(
        name='CodeExecutor',
        code_executor = code_executor
    )

    return code_executor_agent


async def main():

    docker=DockerCommandLineCodeExecutor(
    work_dir='temp',
    timeout=120
)


    code_executor_agent = getCodeExecutorAgent(docker)

    task = TextMessage(
        content=''' Here is the Python Code which You have to run.
```python
print('Hello Wooooooooorld from Kausik Chattapadhyay')````        
''',
    source='User'
    )


    try:
        await docker.start()

        res = await code_executor_agent.on_messages(
            messages=[task],
            cancellation_token=CancellationToken()
        )
        print('result is :',res)

    except Exception as e:
        print(e)
    finally:
        await docker.stop()

if (__name__ == '__main__'):
    asyncio.run(main())

    