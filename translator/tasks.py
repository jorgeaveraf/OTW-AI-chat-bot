import environ

from celery import shared_task
import anthropic
import requests

env = environ.Env(
    ANTHROPIC_API_KEY_translations=str,
)


@shared_task
def translate_document(document_to_translate, system_prompt, url, pb_id=None, contact_id=None):
    client = anthropic.Anthropic(api_key=env('ANTHROPIC_API_KEY_translations'),
                                 default_headers={"anthropic-beta": "max-tokens-3-5-sonnet-2024-07-15"})

    response = client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=8192,
        temperature=0,
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": document_to_translate
            }
        ]
    )
    id_name = 'contact_id' if contact_id else 'pb_id'
    id_value = contact_id if contact_id else pb_id

    data = {
        "translated_html": response.content[-1].text,
        id_name: id_value,
    }

    response = requests.post(url, json=data)

    return response.status_code
