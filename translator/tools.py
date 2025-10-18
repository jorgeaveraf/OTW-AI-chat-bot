from rest_framework.response import Response
from rest_framework import status


def extract_validated_data(serializer, is_pb=False):
    """
    Extracts 'document', 'system_prompt', and 'contact_id' from the validated data of the serializer.

    Args:
        serializer (Serializer): The serializer instance with validated data.

    Returns:
        tuple: A tuple containing the values of 'document', 'system_prompt', and 'contact_id'.
        :param serializer:
        :param is_pb:
    """

    document = serializer.validated_data.get('document')
    system_prompt = serializer.validated_data.get('system_prompt')
    curren_id = serializer.validated_data.get('contact_id') if not is_pb else serializer.validated_data.get('pb_id')
    return document, system_prompt, curren_id
