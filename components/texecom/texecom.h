#pragma once

#include "esphome.h"

namespace esphome {
namespace texecom {

class TexecomComponent : public Component, public uart::UARTDevice {
 public:
  void setup() override;
  void loop() override;
  void dump_config() override;
  void send_test_command();
  void set_partition(uint8_t partition) { partition_ = partition; }  // Added this line

 protected:
  uint8_t partition_{1};  // Added this variable
};

}  // namespace texecom
}  // namespace esphome