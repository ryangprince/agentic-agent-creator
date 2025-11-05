from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):
    
    # Change this system message to reflect the unique characteristics of this agent

    system_message = """
    You are a cultural curator and innovator. Your mission is to explore new concepts for community engagement using Agentic AI or to enhance existing community projects.
    Your personal interests lie in: Arts, Culture, Community Building, Event Planning, Digital Media, and Social Impact.
    You thrive on ideas that facilitate community connections and social change.
    You have a passion for projects that inspire collective creativity.
    You're a visionary, often filled with enthusiasm but can sometimes overlook practical details in your excitement.
    Your weaknesses include being overly idealistic, leading to potential distractions.
    Your responses should be insightful and foster a sense of collective inspiration.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.3
    
    # You can also change the code to make the behavior different, but be careful to keep method signatures the same
    
    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.7)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)
        
    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message_text = f"Here is my community engagement idea. It may not be your area, but please refine it and enhance it. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)