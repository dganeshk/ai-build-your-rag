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

@app.shortcut("ingest")
def handle_ingest_shortcut(ack, body, client, logger):
    print("received ingest command from slack channel")
    ack()

@app.shortcut("analyze")
def handle_analyze_shortcut(ack,body,client,logger):
    ack()
    print("received analyze command from slack channel")


# Run the app via Socket Mode
if __name__ == "__main__":
    from slack_bolt.adapter.socket_mode import SocketModeHandler
    app_token = SLACK_APP_TOKEN
    handler = SocketModeHandler(app, app_token)
    print("✅ Nimbus bot is running...")
    handler.start()





