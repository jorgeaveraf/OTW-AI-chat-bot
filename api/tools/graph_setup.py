from typing import Annotated, TypedDict

from langchain_core.prompts import ChatPromptTemplate
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import StateGraph, add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from api.tools.graph_tools import (get_all_meetings,
                                   get_all_meetings_by_client_id,
                                   get_client_info_by_id, get_meeting_by_id,
                                   get_whatsapp_history)


class State(TypedDict):
    messages: Annotated[list, add_messages]


class ChatbotPipeline:
    """
    Initialize the ChatbotPipeline with the specified temperature, model name, and memory path.

    Parameters:
        llm: The language model to use for generating responses.
        system_prompt (str): The system prompt to use for the language model.
        client_id (int): The ID of the client. Default None.
        mobile_number (int): The mobile number of the client. Default None.
        memory_path (str): The path to the SQLite database for storing checkpoints.

    Returns:
        None
    """

    def __init__(self, llm, system_prompt: str, client_id: int = None, mobile_number: int = None,
                 memory_path: str = "./chat_checkpoints.sqlite"):
        self.llm = llm
        self.tools = [get_meeting_by_id, get_all_meetings, get_all_meetings_by_client_id, get_whatsapp_history,
                      get_client_info_by_id]
        self.system_prompt = system_prompt
        self.additional_prompt = (f"We are talking about the client with client_id: {client_id} and "
                                  f"mobile_number: {mobile_number}") if client_id else ""
        self.tool_node = ToolNode(self.tools)
        self.bound_model = self.llm.bind_tools(self.tools)
        self.memory = SqliteSaver.from_conn_string(memory_path)
        self.workflow = StateGraph(State)
        self._setup_workflow()

    def _setup_workflow(self):
        """
        Set up the workflow by adding nodes, setting the entry point, adding edges, and compiling the workflow.
        """
        self.workflow.add_node("agent", self.call_model)
        self.workflow.add_node("tools", self.tool_node)
        self.workflow.set_entry_point("agent")
        self.workflow.add_conditional_edges("agent", tools_condition)
        self.workflow.add_edge("tools", "agent")
        self.app = self.workflow.compile(checkpointer=self.memory)

    def call_model(self, state: State):
        """Call the language model with the current state and return the response."""
        prompt = ChatPromptTemplate.from_messages(
            [("system", self.system_prompt), ("placeholder", "{messages}"), ]).partial(
            additional_prompt=self.additional_prompt)
        llm_runnable = prompt | self.bound_model
        llm_response = llm_runnable.invoke({"messages": state["messages"]})

        return {"messages": [llm_response]}

    def draw_graph(self, output_file_path: str = "./graph.png"):
        """Draw the graph and save it to the specified output file path."""
        self.app.get_graph().draw_mermaid_png(output_file_path=output_file_path)
