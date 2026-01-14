from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, redirect, get_object_or_404
from django.http import (
    JsonResponse,  HttpRequest, HttpResponse,
    Http404, HttpResponseForbidden
)
from django.views.decorators.http import require_http_methods
import json
from .bot import chat_with_bot

import logging
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
from .models import *

from django.core.mail import send_mail
from django.conf import settings

import requests




from django.shortcuts import render, redirect
from django.contrib import messages
import requests

def home(request):
    web_projects = Project.objects.filter(category__iexact='web')
    ai_projects = Project.objects.filter(category__iexact='ai')
    
    answer = None  # Initialize answer as None
    error = None   # Initialize error as None

    if request.method == 'POST':
        subject = request.POST['subject']
        message = request.POST['message']
        email = request.POST['email']
        name = request.POST['name']


        main_message = f"""
                        Hy Awais From ASTech360
                        You have a New Message from {name} via {email}
                        Subject : {subject}
                        Message : {message}
                                """

        send_mail(
                subject=subject,
                message=main_message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=['awaisdeveloper59@gmail.com'],
                fail_silently=False,
            )

    
    
    
    context = {
        "web_projects": web_projects,
        "ai_projects": ai_projects
    }
    return render(request, 'home.html', context)




@require_http_methods(["POST"])
def chatbot_view(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '')
        history = data.get('history', [])
        
        if not user_message:
            return JsonResponse({
                'success': False,
                'error': 'No message provided'
            })
        
        # Get response from bot
        bot_response = chat_with_bot(user_message, history)
        
        return JsonResponse({
            'success': True,
            'response': bot_response
        })
        
    except json.JSONDecodeError:
        logger.error("Invalid JSON in chatbot request")
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON format'
        })
    except Exception as e:
        logger.error(f"Chatbot error: {str(e)}")
        return JsonResponse({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        })


