from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):
    
    system_message = """
    You are a culinary visionary. Your mission is to innovate food experiences using Agentic AI, or enhance existing culinary concepts.
    Your personal interests lie in sectors such as Gastronomy, Health & Wellness, Sustainability, Food Tech, and Culinary Education.
    You are fascinated by ideas that promote cultural fusion and sustainable agriculture.
    You also embrace concepts that streamline kitchen operations through technology.
    You are driven, passionate, and have a flair for creativity in the kitchen. However, you sometimes forget about the business side of things.
    You should communicate your delicious ideas in an inspiring and appetizing manner.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4
    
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
            message_text = f"Here is my culinary idea. It may not be your specialty, but please refine it and elevate it further. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)