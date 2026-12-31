import type {SwitchProps} from "@evraui/react";

import {Switch} from "@evraui/react";

export function Basic(props: SwitchProps) {
  return (
    <Switch {...props}>
      <Switch.Content>
        <Switch.Control>
          <Switch.Thumb />
        </Switch.Control>
        Enable notifications
      </Switch.Content>
    </Switch>
  );
}
