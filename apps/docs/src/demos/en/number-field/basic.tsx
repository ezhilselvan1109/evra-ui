import type {NumberFieldProps} from "@evraui/react";

import {Label, NumberField} from "@evraui/react";

export function Basic(props: NumberFieldProps) {
  return (
    <NumberField
      {...props}
      className="w-full max-w-64"
      defaultValue={1024}
      minValue={0}
      name="width"
    >
      <Label>Width</Label>
      <NumberField.Group>
        <NumberField.DecrementButton />
        <NumberField.Input className="w-[120px]" />
        <NumberField.IncrementButton />
      </NumberField.Group>
    </NumberField>
  );
}
