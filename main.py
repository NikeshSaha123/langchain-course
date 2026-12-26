import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import OpenAI
from langchain_core.prompts import PromptTemplate
 
load_dotenv()


def main():
    print("Hello from langchain-course!")
    print("API KEY: ", os.environ.get("OPENAI_API_KEY"))
    # Initialize the model


    llm = ChatOpenAI(
        model="openrouter/free",  # Or another OpenAI model name
        temperature=0,
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENAI_API_KEY"],
    )
    information='''
    Elon Musk (born June 28, 1971; age 55) is a South African-born Canadian and American industrialist, e
    ngineer, and technology entrepreneur best known as the CEO and leader of Tesla and SpaceX. He has been r
    anked as the world's wealthiest person in 2025–2026 
    (briefly reaching trillionaire status in June 2026, with wealth rising by $203 billion in 2026).
    '''
    summary_template= '''
    give the informatio {information} for the person I want you to create.
    1. A short crisp summary.
    2. two interesting facts about them.

    '''

    summary_prompt_template = PromptTemplate(
        input_variables = ["information"], template=summary_template
    )

    chain= summary_prompt_template | llm
    response= chain.invoke(input={"information":information})
    print(response.content)

    '''
    # Invoke with a simple string or a list of role/message tuples
    messages = [
        ("system", "You are a helpful assistant."),
        ("human", "Explain LangChain in one sentence."),
    ]

    response = llm.invoke(messages)
    print(response.content)
    '''


if __name__ == "__main__":
    
    main()
