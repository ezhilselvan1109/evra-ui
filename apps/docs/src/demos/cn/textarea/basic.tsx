import type {TextAreaProps} from "@evraui/react";

import {TextArea} from "@evraui/react";

export function Basic(props: TextAreaProps) {
  return (
    <TextArea
      {...props}
      aria-label="快速项目更新"
      className="h-32 w-96"
      placeholder="分享一条简短的项目更新…"
    />
  );
}
