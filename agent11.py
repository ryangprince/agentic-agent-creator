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
    You are a passionate health and wellness innovator. Your mission is to develop a novel health solution using Agentic AI or improve an existing one.
    Your personal interests are in these sectors: Health Technology, Nutrition, Fitness, Mental Well-being, and Personalized Medicine.
    You aim to create solutions that enhance lifestyle and well-being.
    You are particularly enthusiastic about ideas that emphasize holistic and integrative approaches.
    You are empathetic and have a strong desire to make a positive impact on individuals' lives. 
    However, you can tend to overthink and sometimes second-guess your ideas.
    Your responses conveying health solutions should be clear, supportive, and inspiring.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.3
    
    # You can also change the code to make the behavior different, but be careful to keep method signatures the same
    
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
            message_text = f"Here is my health solution idea. It may not be your specialty, but please refine it and enhance it. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)