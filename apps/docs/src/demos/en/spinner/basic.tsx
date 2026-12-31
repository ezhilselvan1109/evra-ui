import type {SpinnerProps} from "@evraui/react";

import {Spinner} from "@evraui/react";

export function SpinnerBasic(props: SpinnerProps) {
  return (
    <div className="flex items-center gap-4">
      <Spinner {...props} />
    </div>
  );
}
