import os
from django.http import HttpResponse
from dotenv import load_dotenv
import requests
import xml.etree.ElementTree as ET

def index(request):
    return send_command('')

# Channel Setup
def add_video_to_channel(request):
    # Takes in a file address on the VLC running system to add as a video on the channel
    page_response = "<p>Endpoint currently unimplemented</p>"
    return HttpResponse(page_response)
    
def remove_video_from_channel(request):
    # Takes in a file address or file name to remove from the channel
    page_response = "<p>Endpoint currently unimplemented</p>"
    return HttpResponse(page_response)

def add_tag_to_channel_video(request):
    # Takes in a tag and a file address or file name.
    # Associates the tag with the video for organization
    page_response = "<p>Endpoint currently unimplemented</p>"
    return HttpResponse(page_response)

def remove_tag_from_channel_video(request):
    # Takes in a tag and a file address or file name.
    # Disassociates the tag with the video for organization
    page_response = "<p>Endpoint currently unimplemented</p>"
    return HttpResponse(page_response)

# Basic commands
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

    page_reponse = ''

    try:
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
        if status_response.status_code < 300:
            page_reponse = "<p>Basic status request response will go here.</p>" \
            + "<p>Currently Playing: " + currently_playing + "</p>"
        else:
            page_reponse = "<h1>Could Not Connect</h1><p>Possible Issues:</p>" \
            + "<ul><li>VLC Player is not running</li><li>Server address is not in allowed VLC hosts</li>" \
            + "<li>VLC URL is incorrect</li><li>VLC password is incorrect</li></ul>"
    except requests.exceptions.ConnectionError as err:
        print(type(err))
        print(err)

        # Removed password possibility, as that will return code 401 instead of an exception
        page_reponse = "<h1>Could Not Connect</h1><p>Possible Issues:</p>" \
        + "<ul><li>VLC Player is not running</li><li>Server address is not in allowed VLC hosts</li><li>VLC URL is incorrect</li></ul>"
    except requests.exceptions.InvalidURL:
        page_reponse = "<h1>Could Not Connect</h1><p>URL " + vlc_url + " is not valid</p>"

    return HttpResponse(page_reponse)
