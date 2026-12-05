import os
from django.http import HttpResponse
from dotenv import load_dotenv
import requests
import xml.etree.ElementTree as ET

def index(request):
    return send_command('')

def play_next(request):
    return send_command('?command=pl_next')

def play_prev(request):
    return send_command('?command=pl_previous')

def resume(request):
    return send_command('?command=pl_forceresume')

def pause(request):
    return send_command('?command=pl_forcepause')

def toggle_shuffle(request):
    return send_command('?command=pl_random')

def toggle_loop(request):
    return send_command('?command=pl_loop')

def toggle_repeat(request):
    return send_command('?command=pl_repeat')

def send_command(command_string):
    load_dotenv()
    vlc_url = "http://" + str(os.getenv("VLC_ADDR")) + ":" + str(os.getenv("VLC_PORT")) + "/requests/status.xml" + command_string
    vlc_auth = ('', str(os.getenv("VLC_PASS")))
    status_response = requests.get(vlc_url, auth = vlc_auth)

    response_tree = ET.ElementTree(ET.fromstring(status_response.text))
    response_root = response_tree.getroot()
    currently_playing = ''
    for info in response_root.findall('./information/category/info'):
        if info.attrib['name'] == "filename":
            currently_playing = info.text
            break
    
    if currently_playing == '':
        currently_playing = "Nothing"

    print(status_response)

    return HttpResponse("<p>Basic status request response will go here.</p>" \
        + "<p>Currently Playing: " + currently_playing + "</p>")
