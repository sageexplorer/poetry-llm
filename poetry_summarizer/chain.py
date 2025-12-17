from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from models import PoemSummary
from llm import get_llm


def build_poem_summary_chain():
    """
    Build and return a LangChain processing pipeline that transforms a user-submitted
    poem into a detailed, structured literary analysis using a large language model.

    This function constructs a three-stage LangChain Expression Language (LCEL) chain:

        1. Prompt Construction
           - Creates a ChatPromptTemplate consisting of:
             • A system message that defines the LLM’s role as an expert literary analyst
               and poetry professor.
             • A user message that instructs the model to produce a comprehensive,
               in-depth explanation of the poem, including themes, symbolism, tone,
               and overall interpretation.
           - Injects structured formatting instructions so the model returns output
             that conforms exactly to the `PoemSummary` Pydantic schema.

        2. Language Model Invocation
           - Uses the `get_llm()` factory to instantiate a GPT-4o-mini chat model.
           - The model receives the formatted prompt and generates a detailed,
             multi-paragraph literary explanation of the poem.

        3. Structured Output Parsing
           - Applies a `PydanticOutputParser` to validate and parse the model’s response.
           - Ensures the output strictly matches the `PoemSummary` data model, providing
             reliable, typed results and guarding against malformed LLM output.

    The resulting chain can be invoked with:
        {"poem": "<poem text>"}

    and will return:
        PoemSummary(summary="<detailed literary explanation>")

    Returns:
        A LangChain runnable sequence composed of:
        ChatPromptTemplate → ChatOpenAI (LLM) → PydanticOutputParser,
        which produces a validated `PoemSummary` object as output.
    """
    llm = get_llm()

    parser = PydanticOutputParser(pydantic_object=PoemSummary)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are an expert literary analyst and poetry professor. "
                "Your task is to produce a detailed, thoughtful, and well-developed explanation of poems. "
                "Do not be brief. Expand fully on meaning, themes, symbolism, tone, and the poet’s intent. "
                "Write in clear, flowing paragraphs as if explaining the poem to an intelligent reader "
                "who wants a deep understanding."
            ),
            (
                "user",
                "Provide a comprehensive, in-depth summary and explanation of the following poem. "
                "Discuss its central message, emotional tone, symbolism, and overall interpretation.\n\n"
                "{poem}\n\n"
                "{format_instructions}"
            ),
        ]
    )

    prompt = prompt.partial(
        format_instructions=parser.get_format_instructions()
    )

    return prompt | llm | parser
