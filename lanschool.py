from requests import post
from keyboard import is_pressed
from random import randint

with open('svrproc42', 'r') as file:
    port = file.read()


def clank():
    try:
        randSite = "https://" + str(randint(100,999999999)) + ".com"
        url = "http://localhost:" + port + "/WebLimit"
        headers = {
            "accept": "*/*",
            "Origin": "http://localhost:" + port,
            "Referer": "http://localhost:"+ port +"/WebLimit",
            "accept-language": "en-US,en;q=0.9,af;q=0.8",
            "content-type": "application/json",
            "sec-fetch-dest": "empty",
            "sec-fetch-mode": "cors",
            "sec-fetch-site": "none",
            "sec-fetch-storage-access": "active"
        }
        body = {"url":randSite}
        print(body)
        a = post(url,data=body,headers=headers,timeout=0.00000000000001)
        print(a.content)
    except:
        print("oops")


while is_pressed('`') != True:
    clank()
