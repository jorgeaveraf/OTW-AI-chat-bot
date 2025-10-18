import json
import re
import time
from datetime import datetime, timedelta

import environ
import pandas as pd
import requests
from langchain_openai import OpenAIEmbeddings

embeddings = OpenAIEmbeddings()

env = environ.Env(
    WOZTELL_API_KEY=str,
    WOZTELL_CHANEL_ID=str,
    zappy_api_key=str,
)

access_token = env('WOZTELL_API_KEY')
channel_id = env('WOZTELL_CHANEL_ID')


def get_member_id(mobile_number):
    if mobile_number.startswith('+'):
        mobile_number = mobile_number[1:]
    base_url = 'https://open.api.woztell.com/v3'
    query = """
    query getMember {
        apiViewer {
            member (externalId: "%s", channelId: "%s"){
                _id
            }
        }
    }
    """ % (mobile_number, channel_id)

    data = {
        "query": query,
        "variables": {}
    }

    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {access_token}'
    }

    response = requests.post(base_url, headers=headers, data=json.dumps(data))

    if response.status_code == 200:
        response_data = response.json()
        member_id = response_data.get('data', {}).get('apiViewer', {}).get('member', {})
        if member_id:
            return member_id.get('_id')
        else:
            print("Error: Can't find memberId.")
            return None
    else:
        print(f"Error: {response.status_code}, {response.text}")
        return None


def process_csv(file_path):
    df = pd.read_csv(file_path)
    whatsapp_chat_history = []

    for _, row in df.iterrows():
        whatsapp_chat_history.append({
            "Date": row["Time (+02:00)"],
            "Sender": "Our team" if row["Sender Type"] == "BOT" else "Client",
            "Message": row["Message Text"]
        })

    return {"whatsapp_chat_history": whatsapp_chat_history}


def pull_data_from_crm(mobile_number):
    member_id = get_member_id(mobile_number)
    if not member_id:
        return "Cannot find member ID with current mobile number."

    base_url = 'https://open.api.woztell.com/v3'

    to_date = int(datetime.now().timestamp() * 1000)
    from_date = int((datetime.now() - timedelta(weeks=4)).timestamp() * 1000)

    query = """
        mutation exportChats($chats:ExportChatsInput!){
            exportChats(input:$chats){
                url
            }
        }
        """

    variables = {
        "chats": {
            "memberId": member_id,
            "from": from_date,
            "to": to_date,
            "timeZone": 2
        }
    }

    data = {
        "query": query,
        "variables": variables
    }

    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {access_token}'
    }

    response = requests.post(base_url, headers=headers, data=json.dumps(data))
    response_data = response.json()
    try:
        file_url = response_data['data']['exportChats']['url']
        return process_csv(file_url)
    except TypeError:
        return {"whatsapp_chat_history": 'No chats in the last 4 weeks.'}


def clean_text(text):
    cleaned_text = re.sub(r'\u200e', '', text)

    return cleaned_text


def split_message(message, max_length=2500):
    message_length = len(message)
    if message_length <= max_length:
        return [message]

    split_messages = []
    for i in range(0, message_length, max_length):
        split_messages.append(message[i:i + max_length])

    return split_messages


def send_cliq_webhook(unique_name, messages):
    url = "https://www.zohoapis.eu/crm/v2/functions/cliq_webhook/actions/execute"
    responses = []
    api_key = env('zappy_api_key')
    headers = {
        "Cookie": ".zcsr_tmp=9392d26f-c29c-4e6a-a1ee-2fa7e7d9647b; zalb_4993755637=2529dcea429f1da9e7a7d44631fcb104"
    }
    for message in messages:
        params = {
            "auth_type": "apikey",
            "zapikey": api_key,
            "unique_name": unique_name,
            "messages": message
        }

        response = requests.post(url, params=params, headers=headers)
        responses.append(response)
        time.sleep(2)

    return responses


def send_zapier_webhook(unique_name, messages):
    url = "https://hooks.zapier.com/hooks/catch/1900010/24mzffu/"
    responses = []

    for message in messages:
        data = {
            "unique_name": unique_name,
            "messages": message
        }

        response = requests.post(url, json=data)

        responses.append(response)
        time.sleep(2)

    return responses
