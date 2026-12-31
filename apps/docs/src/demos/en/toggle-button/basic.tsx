import type {ToggleButtonProps} from "@evraui/react";

import {Heart} from "@gravity-ui/icons";
import {ToggleButton} from "@evraui/react";

export function Basic(props: ToggleButtonProps) {
  return (
    <ToggleButton {...props}>
      <Heart />
      Like
    </ToggleButton>
  );
}
