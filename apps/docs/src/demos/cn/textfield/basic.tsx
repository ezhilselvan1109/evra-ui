import type {TextFieldProps} from "@evraui/react";

import {Input, Label, TextField} from "@evraui/react";

export function Basic(props: TextFieldProps) {
  return (
    <TextField {...props} className="w-full max-w-64" name="email" type="email">
      <Label>邮箱</Label>
      <Input placeholder="输入你的邮箱" />
    </TextField>
  );
}
