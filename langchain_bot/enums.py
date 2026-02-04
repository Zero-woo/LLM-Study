from enum import Enum

class PromptTemplate(str, Enum):
    MESSAGE_PROMPT = """
    This is a message form the Fastcampus e-commerce chatbot's user

    User: {message}
    Customer Center Staff: 
    """