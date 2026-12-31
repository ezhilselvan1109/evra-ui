import type {InputProps} from "@evraui/react";

import {Input} from "@evraui/react";

export function Basic(props: InputProps) {
  return <Input {...props} aria-label="Name" className="w-64" placeholder="Enter your name" />;
}
