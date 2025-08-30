#include "texecom_alarm.h"

namespace esphome {
namespace texecom {

static const char *const TAG = "texecom.alarm_control_panel";

void TexecomAlarm::dump_config() {
  ESP_LOGCONFIG(TAG, "Texecom Alarm Control Panel");
  AlarmControlPanel::dump_config();
}

}  // namespace texecom
}  // namespace esphome