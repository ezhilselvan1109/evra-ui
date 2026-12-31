import type {SwitchProps} from "@evraui/react";

import {Switch} from "@evraui/react";

export function Basic(props: SwitchProps) {
  return (
    <Switch {...props}>
      <Switch.Content>
        <Switch.Control>
          <Switch.Thumb />
        </Switch.Control>
        启用通知
      </Switch.Content>
    </Switch>
  );
}
