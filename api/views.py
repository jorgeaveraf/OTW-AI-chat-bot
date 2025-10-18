from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from api.tools.llm import send_question_to_graph
from api.tools.main_tools import split_message, send_cliq_webhook, send_zapier_webhook

from .models import Contact, CustomerContext, Lead
from .serializers import (AddDataSerializer, AskInfoSerializer,
                          ContactSerializer, LeadSerializer,
                          QuestionSerializer)


class ChatbotView(APIView):

    def post(self, request):
        serializer = QuestionSerializer(data=request.data)
        if serializer.is_valid():
            chat_id = serializer.validated_data['chat_id']
            question = serializer.validated_data['question']
            customer_id = serializer.validated_data['customer_id']
            mobile_number = serializer.validated_data.get('mobile', None)
            chanel_unique_name = serializer.validated_data['chanel_unique_name']

            if customer_id and not mobile_number:
                return Response({'error': 'Mobile number is required with customer_id'},
                                status=status.HTTP_400_BAD_REQUEST)
            try:
                answer, chat_history = send_question_to_graph(question, chat_id, customer_id,
                                                              mobile_number)
            except Exception as e:
                return Response({'error form send_question_to_graph': str(e)},
                                status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            try:
                split_answer = split_message(answer, max_length=1500)
                cliq_response = send_cliq_webhook(unique_name=chanel_unique_name, messages=split_answer)

                return Response({'answer': answer, 'chat_history': chat_history, 'cliq_response': cliq_response}
                                , status=status.HTTP_200_OK)
            except Exception as e:
                return Response({'error from send_cliq_webhook': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CustomerDataView(APIView):
    def post(self, request):
        serializer = AddDataSerializer(data=request.data)
        if serializer.is_valid():
            context_title = serializer.validated_data['title']
            try:
                # Add context to database
                serializer.create(serializer.data)
                context_id = CustomerContext.objects.last().id

                return Response(
                    f'Context was successfully created! Metadata: [Title: {context_title}, Context ID: {context_id}].',
                    status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        context_id = request.query_params.get('context_id')
        if not context_id:
            return Response({'error': 'Parameter context_id is missing.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            context = CustomerContext.objects.get(id=context_id)
            context.delete()

            return Response(f'Context with context_id: {context_id} was successfully deleted.',
                            status=status.HTTP_200_OK)
        except CustomerContext.DoesNotExist:
            return Response({'error': f'Context with context_id {context_id} not found. Please check context_id.'},
                            status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ContactViewSet(APIView):
    def post(self, request):
        try:
            contact_id = request.data.get('contact_id')
            contact = Contact.objects.get(contact_id=contact_id)
            serializer = ContactSerializer(contact, data=request.data)

            is_update = True
        except Contact.DoesNotExist:
            serializer = ContactSerializer(data=request.data)
            is_update = False

        if serializer.is_valid():
            serializer.save()

            return Response(
                f'Contacts have been successfully {"updated" if is_update else "created"}! {serializer.data}',
                status=status.HTTP_200_OK if is_update else status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        contact_id = request.query_params.get('contact_id')
        if not contact_id:
            return Response({'error': 'Parameter contact_id is missing.'}, status=status.HTTP_400_BAD_REQUEST)
        try:
            context = Contact.objects.get(contact_id=contact_id)
            context.delete()

            return Response(f'Contact_id: {contact_id} was successfully deleted.',
                            status=status.HTTP_200_OK)
        except CustomerContext.DoesNotExist:
            return Response({'error': f'Context with contact_id {contact_id} not found. Please check contact_id.'},
                            status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class LeadCreateView(generics.CreateAPIView):
    queryset = Lead.objects.all()
    serializer_class = LeadSerializer


class AskInfo(APIView):
    def get(self, request):
        serializer = AskInfoSerializer(data=request.query_params)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        customer_id = serializer.validated_data['customer_id']

        client_context = CustomerContext.objects.all().filter(client_id=customer_id)
        context_data = [
            {
                "meeting id": context.id,
                "title": context.title,
                "date": context.date,
                'transcript_url': context.transcript_url,
                'video_url': context.video_url,
                'audio_url': context.audio_url,
            }
            for context in client_context
        ]
        if not context_data:
            context_data = [f"No meetings found with customer_id: {customer_id}"]

        return Response({"client_meetings": context_data}, status=status.HTTP_200_OK)
