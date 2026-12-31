"use client";

import type {TimeFieldProps, TimeValue} from "@evraui/react";

import {Label, TimeField} from "@evraui/react";

export function Basic(props: TimeFieldProps<TimeValue>) {
  return (
    <TimeField {...props} className="w-[256px]" name="time">
      <Label>Time</Label>
      <TimeField.Group>
        <TimeField.Input>{(segment) => <TimeField.Segment segment={segment} />}</TimeField.Input>
      </TimeField.Group>
    </TimeField>
  );
}
