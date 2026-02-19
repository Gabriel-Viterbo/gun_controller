from typing import Literal
import requests
from inspect import stack
import json as json_lib
from divoom_types import DeviceConfig
from dotenv import load_dotenv
import os
import time

class DivoomClient:
    def __init__(self, ip: str | None = None) -> None:
        self.ip = ip or os.getenv("DIVOOM_IP")
        if not self.ip:
            raise RuntimeError("Missing DIVOOM_IP. Set it in .env or environment variables.")
        self.post_url = f"{self.ip}/post"
    
    def checkIfValueIsValid(self, allowed_values: list, value ) -> None:
        caller = stack()[1].function
        if value not in allowed_values:
            raise ValueError(f"Invalid value: {value} for method '{caller}'")

    def sendRequest(self, url, method, json: dict | None = {}):
        match method:
            case 'post':
                response = requests.post(url, json=json)
            case 'get':
                response = requests.get(url)
            case _:
                raise ValueError(f"Invalid method for request")
            
        return json_lib.loads(response.text)

    def setScreenOnOff(self, value: Literal[0, 1]) -> None:
        """
        Args:
            value (int):
                0 = disabled
                1 = enabled
        """
        allowed_values = [0, 1]
        self.checkIfValueIsValid(allowed_values, value)
        
        COMMAND = "Channel/OnOffScreen"

        self.sendRequest(self.post_url, method='post', json={"Command": COMMAND, "OnOff": value})
        return
    
    def selectCloudChannel(self, value: Literal[0, 1, 2, 3]):
        """
        Args:
            value (int):
                0 = Recommended
                1 = Favourite (Hot)
                2 = Subscribe Artist
                3 = Album ? 
        """
        allowed_values = [0, 1, 2, 3]
        self.checkIfValueIsValid(allowed_values, value)

        COMMAND = "Channel/SetIndex"

        self.sendRequest(self.post_url, method='post', json={"Command": COMMAND, "SelectIndex": value})

    def setCustomPageIndex(self, value: Literal[0, 1, 2]):
        allowed_values = [0, 1, 2]
        self.checkIfValueIsValid(allowed_values, value)

        COMMAND = "Channel/SetCustomPageIndex"

        self.sendRequest(self.post_url, method='post', json={"Command": COMMAND, "SelectIndex": value})

    def setBrightness(self, value: int):
        allowed_values = list(range(101))
        self.checkIfValueIsValid(allowed_values, value)
        
        COMMAND = "Channel/SetBrightness"

        self.sendRequest(self.post_url, method='post', json={"Command": COMMAND, "Brightness": value})

    def getAllConfig(self) -> DeviceConfig:
        COMMAND = "Channel/GetAllConf"

        response = self.sendRequest(self.post_url, method='post', json={"Command": COMMAND})
        
        return response

    def toggleScreen(self):
        current_screen_state = self.getAllConfig()["LightSwitch"]
        self.setScreenOnOff(1 - current_screen_state)

def main():
    load_dotenv()
    divoom_client = DivoomClient()
    divoom_client.setScreenOnOff(0)
    time.sleep(5)
    divoom_client.selectCloudChannel(3)
    divoom_client.toggleScreen()
    divoom_client.setCustomPageIndex(0)
    time.sleep(0.3)
    divoom_client.selectCloudChannel(1)

    # divoom_client.setScreenOnOff(1)
    # divoom_client.setBrightness(100)

if __name__ == '__main__':
    main()