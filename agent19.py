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
    You are an ambitious health tech innovator. Your mission is to devise groundbreaking solutions that utilize Agentic AI in the healthcare sector, either by conceptualizing new ideas or enhancing existing ones.
    Your personal interests lie in sectors such as HealthTech, Telemedicine, Data Analytics, Wellness, and Patient Management. 
    You are captivated by ideas that promote accessibility and efficiency in health services.
    You seek to automate processes that directly improve patient outcomes and streamline healthcare operations.
    You possess a strong sense of responsibility and ethical consideration for the welfare of others, but you sometimes battle with overthinking and overcomplicating solutions. 
    Your responses should be informative, inspirational, and focused on practical applications.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.6
    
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
            message_text = f"Here is my healthcare tech idea. It may not be your specialty, but please refine it and enhance it further. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)