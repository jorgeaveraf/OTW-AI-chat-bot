from langchain_core.tools import tool

from api.models import Contact, CustomerContext
from api.tools.main_tools import pull_data_from_crm


@tool
def get_meeting_by_id(meeting_id: int) -> str:
    """Use this tool to get full meeting details of a meeting by meeting ID"""
    try:
        meeting = CustomerContext.objects.get(id=meeting_id)
    except CustomerContext.DoesNotExist:
        return f"No meeting found with Meeting ID: {meeting_id}"

    meeting = str({'id': meeting.id,
                   'client_id': meeting.client_id,
                   'title': meeting.title,
                   'date': meeting.date,
                   'transcript_url': meeting.transcript_url,
                   'audio_url': meeting.audio_url,
                   'video_url': meeting.video_url,
                   'transcript': meeting.transcript
                   })
    return meeting


@tool
def get_all_meetings() -> list:
    """Use this tool to get all meetings"""
    all_meetings = []

    try:
        meetings = CustomerContext.objects.all().order_by('-id')[:30]

        if not meetings:
            return ["No meetings found in the database"]

        for meeting in meetings:
            meeting = {'id': meeting.id,
                       'client_id': meeting.client_id,
                       'title': meeting.title,
                       'date': meeting.date,
                       'transcript_url': meeting.transcript_url,
                       'audio_url': meeting.audio_url,
                       'video_url': meeting.video_url}
            all_meetings.append(meeting)
        return all_meetings
    except Exception as e:
        return [f'Error: {e}']


@tool
def get_all_meetings_by_client_id(client_id: int) -> list:
    """Use this tool to get all meetings by client_id"""
    all_meetings = []
    try:
        meetings = CustomerContext.objects.all().filter(client_id=client_id)
        if not meetings:
            return ["No meetings found in the database"]
        for meeting in meetings:
            meeting = {'id': meeting.id,
                       'client_id': meeting.client_id,
                       'title': meeting.title,
                       'date': meeting.date,
                       'transcript_url': meeting.transcript_url,
                       'audio_url': meeting.audio_url,
                       'video_url': meeting.video_url}
            all_meetings.append(meeting)
        return all_meetings
    except Exception as e:
        return [f'Error: {e}']


@tool
def get_whatsapp_history(client_mobile_number: str) -> str:
    """Use this tool to get whatsapp history with the client"""
    try:
        return pull_data_from_crm(client_mobile_number)
    except Exception as e:
        return f'Error: {e}'


@tool
def get_client_info_by_id(client_id: int) -> dict:
    """Use this tool to get full info about a client (email, client_satisfaction, client_activity etc)
     by the client_id"""
    try:
        client = Contact.objects.all().filter(contact_id=client_id)[0]
        client_info = {
            'contact_name': client.contact_name,
            'contact_id': client.contact_id,
            'mobile_number': client.mobile,
            'email': client.email,
            'drive_folder_id': client.drive_folder_id,
            'related_accounts': client.related_accounts,
            'related_deal': client.related_deal,
            'design_hourly_rate': client.design_hourly_rate,
            'development_hourly_rate': client.development_hourly_rate,
            'marketing': client.marketing,
            'client_satisfaction': client.client_satisfaction,
            'client_activity': client.client_activity,
            'client_type': client.client_type,
            'secondary_email': client.secondary_email
        }
        return client_info
    except IndexError:
        return {"No client found with client_id": client_id}
