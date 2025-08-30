import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import uart
from esphome.const import CONF_ID
from esphome.components import alarm_control_panel, binary_sensor

# Declare that this component depends on the UART component
DEPENDENCIES = ['uart']

# Create a namespace for our component
texecom_ns = cg.esphome_ns.namespace('texecom')
TexecomComponent = texecom_ns.class_('TexecomComponent', cg.Component, uart.UARTDevice)

CONF_TEXECOM_ID = 'texecom_id'

# Configuration schema
CONFIG_SCHEMA = cv.Schema({
    cv.GenerateID(): cv.declare_id(TexecomComponent),
}).extend(uart.UART_DEVICE_SCHEMA)

# Function to set up the main component
async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await uart.register_uart_device(var, config)

# Schema for components that depend on the main texecom component
def texecom_schema(value):
    return cv.Schema({
        cv.GenerateID(CONF_TEXECOM_ID): cv.use_id(TexecomComponent),
    }).extend(value)

# Register our alarm control panel
@alarm_control_panel.ALARM_CONTROL_PANEL_SCHEMA.register('texecom')
def texecom_alarm_to_code(config):
    var = yield alarm_control_ppanel.new_alarm_control_panel(config)
    texecom = yield cg.get_variable(config[CONF_TEXECOM_ID])
    cg.add(var.set_parent(texecom))
    return var

# Register our binary sensor
@binary_sensor.BINARY_SENSOR_SCHEMA.register('texecom')
def texecom_binary_sensor_to_code(config):
    var = yield binary_sensor.new_binary_sensor(config)
    texecom = yield cg.get_variable(config[CONF_TEXECOM_ID])
    cg.add(var.set_parent(texecom))
    return var