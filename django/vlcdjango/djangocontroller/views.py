import os
from django.http import HttpResponse
from dotenv import load_dotenv
import requests

def index(request):
    load_dotenv()
    vlc_url = "http://" + str(os.getenv("VLC_ADDR")) + ":" + str(os.getenv("VLC_PORT")) + "/requests/status.xml"
    vlc_auth = ('', str(os.getenv("VLC_PASS")))
    status_response = requests.get(vlc_url, auth = vlc_auth)
    print(status_response)

    return HttpResponse("<p>Basic status request response will go here.</p>" \
        + '<?xml version+"1.0" encoding="UTF-8" ?>' + status_response.text)
