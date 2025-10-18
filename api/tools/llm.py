import environ
from langchain_anthropic import ChatAnthropic
from langchain_google_vertexai import ChatVertexAI
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from api.models import ChatsHistory, ModelSettings

from .graph_setup import ChatbotPipeline

env = environ.Env(
    OPENAI_API_KEY=str,
    ANTHROPIC_API_KEY_bot=str,
    GOOGLE_API_KEY=str
)

embeddings = OpenAIEmbeddings()


def send_question_to_graph(question, chat_id, client_id=None, mobile_number=None):
    model_settings: ModelSettings = get_model_settings(settings_id=2)
    chat_history = []

    llm = create_llm(model_name=model_settings.model_name, model_temperature=model_settings.temperature)
    chatbot = ChatbotPipeline(llm=llm, system_prompt=model_settings.system_prompt, client_id=client_id,
                              mobile_number=mobile_number)

    user_messages, created = ChatsHistory.objects.get_or_create(chat_id=chat_id)

    app = chatbot.app
    config = {'configurable': {"thread_id": chat_id}}
    response = app.invoke({"messages": [question]}, config=config)
    answer = response["messages"][-1].content

    for message in user_messages.messages:
        chat_history.append(("human", message['human']))
        chat_history.append(("ai", message['assistant']))
    user_messages.messages.append({'human': question, 'assistant': answer})
    user_messages.save()

    return answer, chat_history


def create_llm(model_name, model_temperature, project_id=None):
    if model_name in ['gpt-3.5-turbo', 'gpt-4o', 'gpt-4-turbo']:
        return ChatOpenAI(model=model_name, temperature=model_temperature)
    elif model_name == 'gemini-pro':
        return ChatVertexAI(
            model=model_name,
            temperature=model_temperature,
            project=project_id
        )
    elif model_name in ['claude-3-haiku-20240307', 'claude-3-5-sonnet-20240620']:
        return ChatAnthropic(model=model_name, temperature=model_temperature, api_key=env('ANTHROPIC_API_KEY_bot'))
    else:
        raise ValueError(f"Unsupported model name: {model_name}")


def get_model_settings(settings_id=1):
    model_settings = ModelSettings.objects.get(settings_id=settings_id)
    return model_settings
