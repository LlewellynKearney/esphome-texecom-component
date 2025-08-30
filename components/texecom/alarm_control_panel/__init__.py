import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import alarm_control_panel
from esphome.const import CONF_ID
from esphome.components.texecom import CONF_TEXECOM_ID

DEPENDENCIES = ['texecom']

texecom_ns = cg.esphome_ns.namespace('texecom')
TexecomAlarm = texecom_ns.class_('TexecomAlarm', alarm_control_panel.AlarmControlPanel)

CONFIG_SCHEMA = alarm_control_panel.ALARM_CONTROL_PANEL_SCHEMA.extend({
    cv.GenerateID(): cv.declare_id(TexecomAlarm),
    cv.Required(CONF_TEXECOM_ID): cv.use_id(texecom_ns.TexecomComponent),
})

async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await alarm_control_panel.register_alarm_control_panel(var, config)
    texecom = await cg.get_variable(config[CONF_TEXECOM_ID])
    cg.add(var.set_parent(texecom))