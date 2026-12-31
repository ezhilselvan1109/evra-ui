"use client";

import type {ButtonProps} from "@evraui/react";

import {Button} from "@evraui/react";

export function Basic(props: ButtonProps) {
  return (
    <Button {...props} onPress={() => console.log("按钮已按下")}>
      点我
    </Button>
  );
}
