import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import Agent, Runner, set_tracing_disabled, OpenAIChatCompletionsModel


def hello_agent():
    load_dotenv()

    prompt = input("Enter your prompt: ")
    

    set_tracing_disabled(True)

    key = os.getenv("GEMINI_API_KEY")
    
    if not key:
        print("ERROR: GEMINI_API_KEY not found in .env")
        return

    client = AsyncOpenAI(
        api_key=key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    model = OpenAIChatCompletionsModel(
        model="gemini-2.0-flash",  # Choose any Gemini model like "gemini-2.5-flash"
        openai_client=client
    )

    agent = Agent(
        name="hello_agent",
        instructions="You are helpfull assistant.",
        model=model
    )

    result = Runner.run_sync(agent, prompt)
    print(result.final_output)

def main():
        hello_agent()

if __name__ == "__main__":
    main()



# import os
# from dotenv import load_dotenv
# from openai import AsyncOpenAI
# from agents import Agent, Runner, set_tracing_disabled, OpenAIResponsesModel


# def hello_agent():
#     load_dotenv()

#     prompt = input("Enter your prompt: ")
    

#     set_tracing_disabled(True)

    
#     key = os.getenv("OPENAI_API_KEY")
    
#     if not key:
#         print("ERROR: OPENAI_API_KEY not found in .env")
#         return

#     client = AsyncOpenAI(
#         api_key=key,
#     )

#     model = OpenAIResponsesModel(

#         model="gpt-4o-mini",  
    
#         openai_client=client
#     )

#     agent = Agent(
#         name="hello_agent",
#         instructions="You are helpfull assistant.",
#         model=model
#     )

#     result = Runner.run_sync(agent, prompt)
#     print(result.final_output)

# def main():
#     #   prompt = input("Enter your prompt: ")
#     #   hello_agent(prompt)
#         hello_agent()

# if __name__ == "__main__":
#     main()

