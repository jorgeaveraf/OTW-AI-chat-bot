from rest_framework import status
from rest_framework.views import APIView
from .serializers import TranslateSerializer, CrmTranslateSerializer
from rest_framework.response import Response
from .tasks import translate_document
from .tools import extract_validated_data


class TranslateInternalDocumentView(APIView):
    def post(self, request):
        serializer = TranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, pb_id = extract_validated_data(serializer, is_pb=True)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2u200rh/"
            translate_document.delay(document, system_prompt, url, pb_id=pb_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateClientDocumentView(APIView):
    def post(self, request):
        serializer = TranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, pb_id = extract_validated_data(serializer, is_pb=True)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2u2vxd1/"
            translate_document.delay(document, system_prompt, url, pb_id=pb_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateCrmDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2u6fdp9/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateTelephonyDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umn3hw/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateInventoryDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umn5cl/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateBooksPaymentDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umnsdu/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateProjectsDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umngz6/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateVaultDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umnqcv/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateDeskDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umnl0p/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateCliqDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umnecj/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslatePeopleHrDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umn0tk/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateFlowDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umnppy/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateSalesProcessDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2umnvtj/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateCrmDashboardDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2um7ubc/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateZohoUsersDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2um7t3s/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateMarketingDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2um7m9s/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TranslateBookingsDocumentView(APIView):
    def post(self, request):
        serializer = CrmTranslateSerializer(data=request.data)

        if serializer.is_valid():
            document, system_prompt, contact_id = extract_validated_data(serializer)
            url = "https://hooks.zapier.com/hooks/catch/1900010/2um71cn/"
            translate_document.delay(document, system_prompt, url, contact_id=contact_id)

            return Response({'status': 'Success, the client document will be translated.'},
                            status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
