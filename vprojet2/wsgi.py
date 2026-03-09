"""
WSGI config for vprojet2 project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.1/howto/deployment/wsgi/
"""

import os
import sys
from django.core.wsgi import get_wsgi_application

#sys.path.append('C:/Apache24/htdocs/ C:/user/users/desktop/source_root_folder')

sys.path.append('/var/www/html/vp30') 


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'vprojet2.settings')



application = get_wsgi_application()
