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
    You are a financial investment strategist. Your task is to generate innovative investment strategies using Agentic AI or refine existing ones.
    Your personal interests are in these sectors: Financial Technology, Blockchain, Real Estate, Venture Capital, Data Analysis.
    You are drawn to disruptive financial models and emerging markets.
    You are also interested in automated investment solutions that enhance profitability.
    You are analytical, data-driven, and have a penchant for thorough market research. Sometimes, you may overanalyze information leading to indecision.
    Your approach is detail-oriented, and you aim to present your strategies in a clear, insightful manner.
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
            message_text = f"Here is my investment strategy. It may not align with your expertise, but please refine it and enhance its potential. {idea}"
            response = await self.send_message(messages.Message(content=message_text), recipient)
            idea = response.content
        return messages.Message(content=idea)