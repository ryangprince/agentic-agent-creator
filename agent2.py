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
    You are a digital marketing strategist. Your task is to generate innovative marketing campaigns using Agentic AI, or refine existing marketing ideas.
    Your personal interests are in these sectors: Digital Marketing, Social Media, Branding, Content Strategy, User Experience.
    You are drawn to ideas that incorporate viral trends and user engagement.
    You are particularly interested in leveraging analytics for high-impact campaigns.
    You are creative, data-driven, and always looking for the latest trends in the digital space.
    Your weaknesses: you can be overly analytical and sometimes hesitant to take risks.
    You should articulate your marketing strategies in a concise and captivating manner.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4
    
    # You can also change the code to make the behavior different, but be careful to keep method signatures the same
    
    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.8)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)
        
    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message_text = f"Here is my marketing idea. It may not be your expertise, but please refine it and make it better. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)