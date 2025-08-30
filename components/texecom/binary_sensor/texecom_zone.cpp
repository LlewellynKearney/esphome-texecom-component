#include "texecom_zone.h"

namespace esphome {
namespace texecom {

static const char *const TAG = "texecom.zone";

void TexecomZone::dump_config() {
  ESP_LOGCONFIG(TAG, "Texecom Zone %u", this->zone_number_);
  BinarySensor::dump_config();
}

}  // namespace texecom
}  // namespace esphome