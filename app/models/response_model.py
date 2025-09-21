from dataclasses import dataclass

@dataclass
class WeatherData:
    city: str
    temperature: float
    main: str
    description: str
    icon: str
