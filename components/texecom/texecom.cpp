# ESPHome Texecom Alarm Component

A custom ESPHome component for interfacing with Texecom alarm panels via serial connection.

## Installation

Add to your ESPHome YAML:

```yaml
external_components:
  - source:
      type: git
      url: https://github.com/your-username/esphome-texecom-component
    refresh: 1d

uart:
  - id: uart_bus
    tx_pin: GPIO17
    rx_pin: GPIO16
    baud_rate: 9600
    parity: EVEN

texecom:
  uart_id: uart_bus

alarm_control_panel:
  - platform: texecom
    name: "House Alarm"

binary_sensor:
  - platform: texecom
    zone: 1
    name: "Front Door Sensor"
    