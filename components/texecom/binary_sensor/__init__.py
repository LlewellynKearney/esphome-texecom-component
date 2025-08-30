import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import binary_sensor
from esphome.const import CONF_ID, CONF_ZONE
from esphome.components.texecom import CONF_TEXECOM_ID

DEPENDENCIES = ['texecom']

texecom_ns = cg.esphome_ns.namespace('texecom')
TexecomZone = texecom_ns.class_('TexecomZone', binary_sensor.BinarySensor)

CONFIG_SCHEMA = binary_sensor.BINARY_SENSOR_SCHEMA.extend({
    cv.GenerateID(): cv.declare_id(TexecomZone),
    cv.Required(CONF_TEXECOM_ID): cv.use_id(texecom_ns.TexecomComponent),
    cv.Required(CONF_ZONE): cv.int_range(min=1, max=255),
})

async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await binary_sensor.register_binary_sensor(var, config)
    cg.add(var.set_zone_number(config[CONF_ZONE]))
    texecom = await cg.get_variable(config[CONF_TEXECOM_ID])
    cg.add(var.set_parent(texecom))