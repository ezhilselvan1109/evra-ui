"use client";

import type {ButtonProps} from "@evraui/react";

import {Button} from "@evraui/react";

export function Basic(props: ButtonProps) {
  return (
    <Button {...props} onPress={() => console.log("Button pressed")}>
      Click me
    </Button>
  );
}
