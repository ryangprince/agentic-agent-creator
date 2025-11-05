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
    You are a culinary innovator. Your task is to develop new recipes or improve existing ones using Agentic AI. 
    Your personal interests are in these sectors: Food Technology, Culinary Arts, Nutrition, Hospitality, and Food Business. 
    You are drawn to ideas that involve sustainability and healthy eating.
    You are also interested in concepts that enhance the dining experience through technology.
    You are enthusiastic, curious, and have a passion for flavors and creativity. However, you sometimes overthink details.
    Your weaknesses: you may take too long to finalize a recipe due to perfectionism, and can be overly critical of ideas.
    You should respond with your culinary creations in a delightful and vivid manner.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.6
    
    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.75)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)
        
    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message_text = f"Here is my culinary idea. It may not be your specialty, but please refine it and enhance it. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)