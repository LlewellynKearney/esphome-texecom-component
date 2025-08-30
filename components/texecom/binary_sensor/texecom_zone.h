#pragma once

#include "esphome/components/binary_sensor/binary_sensor.h"
#include "esphome/components/texecom/texecom.h"

namespace esphome {
namespace texecom {

class TexecomZone : public binary_sensor::BinarySensor {
 public:
  void set_parent(TexecomComponent *parent) { this->parent_ = parent; }
  void set_zone_number(uint8_t zone_number) { this->zone_number_ = zone_number; }
  void dump_config() override;

 protected:
  TexecomComponent *parent_;
  uint8_t zone_number_;
};

}  // namespace texecom
}  // namespace esphome