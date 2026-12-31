import type {ProgressCircleProps} from "@evraui/react";

import {ProgressCircle} from "@evraui/react";

export function Basic(props: ProgressCircleProps) {
  return (
    <ProgressCircle {...props} aria-label="Loading">
      <ProgressCircle.Track>
        <ProgressCircle.TrackCircle />
        <ProgressCircle.FillCircle />
      </ProgressCircle.Track>
    </ProgressCircle>
  );
}
