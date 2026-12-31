"use client";

import type {ColorAreaProps} from "@evraui/react";

import {ColorArea} from "@evraui/react";

export function ColorAreaBasic(props: ColorAreaProps) {
  return (
    <ColorArea {...props} defaultValue="rgb(116, 52, 255)">
      <ColorArea.Thumb />
    </ColorArea>
  );
}
