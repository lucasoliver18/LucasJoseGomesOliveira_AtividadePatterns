from abc import ABC, abstractmethod


class TemperatureObserver(ABC):
    @abstractmethod
    def on_temperature_changed(self, temp: float) -> None:
        pass


class WeatherStation:
    def __init__(self):
        self._observers: list[TemperatureObserver] = []
        self._temperature: float = 0.0

    def subscribe(self, observer: TemperatureObserver) -> None:
        self._observers.append(observer)

    def unsubscribe(self, observer: TemperatureObserver) -> None:
        self._observers.remove(observer)

    def set_temperature(self, temp: float) -> None:
        self._temperature = temp
        self._notify_observers()

    def _notify_observers(self) -> None:
        for observer in self._observers:
            observer.on_temperature_changed(self._temperature)


class ConsoleDisplay(TemperatureObserver):
    def on_temperature_changed(self, temp: float) -> None:
        print(f"Display: temperatura = {float(temp)}")


class FanController(TemperatureObserver):
    def on_temperature_changed(self, temp: float) -> None:
        if temp > 28:
            print("Ventilador: LIGAR")
        else:
            print("Ventilador: DESLIGAR")


if __name__ == "__main__":
    station = WeatherStation()

    display = ConsoleDisplay()
    fan = FanController()

    station.subscribe(display)
    station.subscribe(fan)

    station.set_temperature(26)
    station.set_temperature(30)

    station.unsubscribe(display)

    station.set_temperature(27)