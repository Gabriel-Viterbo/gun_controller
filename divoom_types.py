from typing import TypedDict, Literal, Annotated

Brightness = Annotated[int, "range: 0..100"]
LightSwitch = Literal[0, 1]
error_code = Literal[0]

class Default(TypedDict):
    error_code: error_code

class DeviceConfig(TypedDict):
    Brightness: Brightness
    RotationFlag: int
    ClockTime: int
    GalleryTime: int
    SingleGalleryTime: int
    PowerOnChannelId: int
    GalleryShowTimeFlag: int
    CurClockId: int
    Time24Flag: int
    TemperatureMode: int
    GyrateAngle: int
    MirrorFlag: int
    LightSwitch: LightSwitch
    error_code: error_code