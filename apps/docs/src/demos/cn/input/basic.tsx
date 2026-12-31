import type {InputProps} from "@evraui/react";

import {Input} from "@evraui/react";

export function Basic(props: InputProps) {
  return <Input {...props} aria-label="姓名" className="w-64" placeholder="输入你的姓名" />;
}
