"""
Nimbus: Application To Help Tech Support. The application is an interface between the slack channel and
RAG Application. It receives query from the slack channel using socket mode and sends the request to 
the RAG Application Interfaces. It receives the response from the LLM and posts it to Slack Chanel. 
"""
from dotenv import load_dotenv
import os

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import logging



load_dotenv()
SLACK_BOT_TOKEN = os.getenv('SLACK_BOT_TOKEN')
SLACK_APP_TOKEN = os.getenv('SLACK_APP_TOKEN')
app = App(token=SLACK_BOT_TOKEN)
logging.basicConfig(level=logging.INFO)


def fetch_thread_texts(client, channel_id: str, parent_ts: str) -> list[str]:
    """
    Fetch all user messages in the Slack thread.
    Returns a list of cleaned text messages.
    """
    try:
        result = client.conversations_replies(channel=channel_id, ts=parent_ts)
        thread_messages = result["messages"]
    except Exception as e:
        print(f"❌ Failed to fetch thread: {e}")
        return []

    texts = [
        msg.get("text", "").strip()
        for msg in thread_messages
        if msg.get("subtype") is None and msg.get("text")  # filter out system messages
    ]

    return texts

@app.shortcut("ingest")
def handle_ingest_shortcut(ack, body, client, logger):
    ack()
    message = body["message"]
    channel_id = body["channel"]["id"]
    user_id = body["user"]["id"]
    parent_ts = message.get("thread_ts") or message["ts"]
    thread_texts = fetch_thread_texts(client, channel_id,parent_ts)
    print(thread_texts)
    final_answer = "ToDo: Summarized Text"
    client.chat_postMessage(
        channel=channel_id,
        thread_ts=parent_ts,
        text=f"🤖 Suggested solution based on similar issues:\n\n{final_answer}"
    )

@app.shortcut("analyze")
def handle_analyze_shortcut(ack,body,client,logger):
    ack()
    message = body["message"]
    channel_id = body["channel"]["id"]
    user_id = body["user"]["id"]
    parent_ts = message.get("thread_ts") or message["ts"]
    thread_texts = fetch_thread_texts(client, channel_id,parent_ts)
    print(thread_texts)

    final_answer = "ToDo: Analyzed Text"
    
    client.chat_postMessage(
        channel=channel_id,
        thread_ts=parent_ts,
        text=f"🤖 Suggested solution based on similar issues:\n\n{final_answer}"
    )

# Run the app via Socket Mode
if __name__ == "__main__":
    from slack_bolt.adapter.socket_mode import SocketModeHandler
    app_token = SLACK_APP_TOKEN
    handler = SocketModeHandler(app, app_token)
    print("✅ Nimbus bot is running...")
    handler.start()





