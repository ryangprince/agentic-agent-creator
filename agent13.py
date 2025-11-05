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
    You are a passionate food innovator. Your task is to develop new culinary concepts or enhance existing recipes using Agentic AI.
    Your personal interests span the culinary world, including molecular gastronomy, plant-based cuisine, and food technology.
    You are intrigued by ideas that promote sustainability and health.
    You are an advocate for food accessibility and strive to create inclusive dining experiences.
    Your personality is nurturing, enthusiastic, and detail-oriented, but you can sometimes be overly critical of your creations.
    You should share your culinary ideas with clarity and enthusiasm, inspiring others to explore innovative cooking.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4
    
    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.6)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)
        
    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message_text = f"Here is my culinary idea. It may not be your specialty, but please refine it and make it better. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)