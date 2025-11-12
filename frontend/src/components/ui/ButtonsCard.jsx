"use client";

import React from "react";
import { cn } from "../../lib/utils";

export const ButtonsCard = ({
  children,
  className,
  onClick
}) => {
  return (
    <div
      onClick={onClick}
      className={cn(
        "h-auto w-full bg-white rounded-xl border border-neutral-100 dark:bg-black dark:border-white/[0.2] hover:border-neutral-200 dark:hover:border-white/[0.3] group/btn overflow-hidden relative flex items-center justify-center cursor-pointer transition-all duration-200 shadow-lg hover:shadow-xl",
        className
      )}>
      <div className="absolute inset-0 dark:bg-dot-white/[0.1] bg-dot-black/[0.1] opacity-30" />
      <div className="relative z-40 w-full flex items-center justify-center px-8 py-4">{children}</div>
    </div>
  );
};

