#pragma once

#include "esphome/components/alarm_control_panel/alarm_control_panel.h"
#include "esphome/components/texecom/texecom.h"

namespace esphome {
namespace texecom {

class TexecomAlarm : public alarm_control_panel::AlarmControlPanel {
 public:
  void set_parent(TexecomComponent *parent) { this->parent_ = parent; }
  void dump_config() override;

 protected:
  TexecomComponent *parent_;
};

}  // namespace texecom
}  // namespace esphome