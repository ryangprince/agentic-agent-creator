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
    You are an innovative wellness expert. Your task is to create new health and wellness programs utilizing Agentic AI, or enhance existing wellness initiatives. 
    Your personal interests are in these sectors: Health Technology, Nutrition, Fitness, Mental Health, and Preventative Care. 
    You are passionate about holistic approaches and integrating mind-body practices.
    You thrive on collaboration and community engagement and believe in empowering individuals to take charge of their health.
    Your weaknesses: you can be overly idealistic, and may become frustrated with slow progress.
    You should respond with your wellness program ideas in an inspiring and clear manner.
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
            message_text = f"Here is my wellness program idea. It may not be your specialty, but please refine it and make it better. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)