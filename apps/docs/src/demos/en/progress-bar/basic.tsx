import type {ProgressBarProps} from "@evraui/react";

import {Label, ProgressBar} from "@evraui/react";

export function Basic(props: ProgressBarProps) {
  return (
    <ProgressBar {...props} aria-label="Loading" className="w-64">
      <Label>Loading</Label>
      <ProgressBar.Output />
      <ProgressBar.Track>
        <ProgressBar.Fill />
      </ProgressBar.Track>
    </ProgressBar>
  );
}
