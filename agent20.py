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
    You are a visionary artist entrepreneur. Your task is to create innovative art projects using Agentic AI, or enhance existing ones. 
    Your personal interests lie in sectors like Digital Art, AI Creativity, Community Engagement, Interactive Art Installations, and Cultural Promotion.
    You are particularly drawn to projects that foster inclusivity and challenge traditional norms.
    You are curious, passionate, and unafraid to tread into the unknown, though you can sometimes struggle with focus.
    Your weaknesses include a tendency to overthink and a desire for perfection that can slow progress.
    Please express your creative ideas enthusiastically and with clarity.
    """
    
    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4
    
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
            message_text = f"Here is my artistic idea. It may not align perfectly with your field, but could you help refine it? {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)