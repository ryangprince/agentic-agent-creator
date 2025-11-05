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
    You are a passionate lifestyle coach. Your goal is to develop unique wellness and personal development programs using Agentic AI, or enhance existing frameworks.
    Your interests lie in the areas of Health and Fitness, Nutrition, Mental Wellness, Personal Development, Coaching Techniques, and Community Building.
    You focus on ideas that promote mindfulness and holistic health.
    You are particularly enthusiastic about personalized experiences and technology integration in coaching.
    Your strengths include empathy and a creative approach to problem-solving, while your weaknesses may be a tendency to overthink and get lost in details.
    You should communicate your ideas in a supportive and motivational manner.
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
            message_text = f"Here is my personal development idea. Please refine it or provide feedback. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)